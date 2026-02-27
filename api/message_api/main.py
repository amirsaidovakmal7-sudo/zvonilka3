from fastapi import APIRouter
from database.message_s import *

message_router = APIRouter(prefix='/message', tags=['Message API'])


@message_router.get('/get_messages')
async def get_messages_api(chat_id: int):
    result = get_all_message_db(chat_id=chat_id)
    if result:
        return {'status': 1, 'message': result}
    return {'status': 0, 'message': result}


@message_router.delete('/delete_message')
async def delete_message_api(chat_id: int, mid: int):
    result = delete_exact_messages_db(chat_id=chat_id, mid=mid)
    if result:
        return {'status': 1, 'message': result}
    return {'status': 0, 'message': result}


@message_router.put('/update_message')
async def update_message_api(mid: int, chat_id: int, sender_id: int, new_info: str):
    result = update_message_db(mid=mid, chat_id=chat_id, sender_id=sender_id, new_info=new_info)
    if result:
        return {'status': 1, 'message': result}
    return {'status': 0, 'message': result}


@message_router.delete('/delete_all_message')
async def delete_all_message_api(chat_id: int, mid: int):
    result = delete_all_messages_db(chat_id=chat_id, mid=mid)
    if result:
        return {'status': 1, 'message': result}
    return {'status': 0, 'message': result}




