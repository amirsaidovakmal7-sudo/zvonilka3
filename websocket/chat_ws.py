from fastapi import WebSocket, WebSocketDisconnect
from fastapi import APIRouter
from database.chat_s import check_user_db
from database.message_s import create_message_db, check_message, delete_exact_messages_db, delete_all_messages_db, update_message_db

ws_router = APIRouter(prefix='/ws', tags=['WebSocket API'])


class ConnectionManager:
    def __init__(self):
        self.active_connections = {}

    async def connect(self, chat_id: int, websocket: WebSocket, user_id: int):
        if chat_id not in self.active_connections:
            self.active_connections[chat_id] = []
        self.active_connections[chat_id].append((websocket, user_id))

    async def disconnect(self, chat_id: int, websocket: WebSocket, user_id: int):
        if chat_id in self.active_connections:
            self.active_connections[chat_id] = [(ws, sender_id) for ws, sender_id
                                                in self.active_connections[chat_id] if ws != websocket]
    def is_user_online(self, chat_id: int, user_id: int):
        if chat_id not in self.active_connections:
            return False
        for ws, uid in self.active_connections[chat_id]:
            if uid == user_id:
                return True
        return False

    async def broadcast(self, chat_id: int, message: dict, user_id: int):
        if chat_id in self.active_connections:
            for ws, sender_id in self.active_connections[chat_id]:
                if sender_id != user_id:
                    await ws.send_json(message)



manager = ConnectionManager()


@ws_router.websocket('/chat/{chat_id}/{user_id}')
async def ws_connection(websocket: WebSocket, chat_id: int, user_id: int):
    if check_user_db(chat_id, user_id):
        await websocket.accept()
        await manager.connect(chat_id, websocket, user_id)
        status_broadcast ={'type': 'user_status', 'user_id': user_id,
                                    'chat_id': chat_id, 'status': 'online'}
        await manager.broadcast(chat_id, status_broadcast, user_id)
        try:
            while True:
                message = await websocket.receive_json()
                event = message.get('type')
                if event == 'chat_message':
                    text = message.get('text')
                    image_path = message.get('image_path')
                    if text or image_path:
                        create_message_db(chat_id=chat_id, sender_id=user_id, text=text, image_path=image_path)
                        send_message = {'type': event, 'chat_id': chat_id, 'sender_id': user_id}
                        if text:
                            send_message['text'] = text
                        if image_path:
                            send_message['image_path'] = image_path
                        await manager.broadcast(chat_id, send_message, user_id)
                if event == 'delete_message':
                    message_id = message.get('message_id')
                    if check_message(message_id, chat_id):
                        delete_exact_messages_db(chat_id, message_id)
                        send_broadcast = {'type': event, 'chat_id': chat_id, 'message_id': message_id}
                        await manager.broadcast(chat_id, send_broadcast, user_id)
                if event == 'delete_all_messages':
                    delete_all_messages_db(chat_id)
                    send_broadcast = {'type': event, 'chat_id': chat_id}
                    await manager.broadcast(chat_id, send_broadcast, user_id)
                if event == 'edit_message':
                    message_id = message.get('message_id')
                    new_text = message.get('new_text')
                    if new_text is not None and update_message_db(message_id, chat_id, user_id, new_text):
                        send_broadcast = {'type': event, 'chat_id': chat_id, 'user_id': user_id, 'message_id': message_id, 'new_text': new_text}
                        await manager.broadcast(chat_id, send_broadcast, user_id)

        except WebSocketDisconnect:
            await manager.disconnect(chat_id, websocket, user_id)
            status_broadcast = {'type': 'user_status', 'user_id': user_id,
                                'chat_id': chat_id, 'status': 'offline'}
            await manager.broadcast(chat_id, status_broadcast, user_id)
    else:
        await websocket.close()






