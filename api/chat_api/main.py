from fastapi import APIRouter
from database.chat_s import *


chat_router = APIRouter(prefix='/chat', tags=['Chat API'])


@chat_router.post('/create_chat')
async def create_chat_api(type_chat: str):
    result = create_chat_db(type_chat=type_chat)
    return {'status': 1, 'message': result}


@chat_router.delete('/delete_chat')
async def delete_chat_api(chat_id: int):
    result = delete_chat_db(chat_id=chat_id)
    if result:
        return {'status': 1, 'message': result}
    return {'status': 0, 'message': result}


@chat_router.get('/get_all_chats')
async def get_all_user_chats_api(user_id: int):
    result = get_all_user_chats_db(user_id=user_id)
    if result:
        return {'status': 1, 'message': result}
    return {'status': 0, 'message': result}


@chat_router.get('/get_exact_chat')
async def get_exact_chat_api(user_id: int, chat_id: int):
    result = get_all_or_exact_chat_db(user_id=user_id, chat_id=chat_id)
    if result:
        return {'status': 1, 'message': result}
    return {'status': 0, 'message': result}


@chat_router.get('/get_chat_member')
async def get_chat_member_api(chat_id: int):
    result = get_chat_member_db(chat_id=chat_id)
    if result:
        return {'status': 1, 'message': result}
    return {'status': 0, 'message': result}


@chat_router.post('/add_member_chat')
async def add_member_for_group_chat(chat_id: int, user_id: int):
    result = create_chat_member_db(chat_id=chat_id, user_id=user_id)
    return {'status': 1, 'message': result}


@chat_router.post('/leave_from_chat')
async def leave_from_chat_api(chat_id: int, user_id: int):
    result = leave_from_chat_db(chat_id=chat_id, user_id=user_id)
    if result:
        return {'status': 1, 'message': result}
    return {'status': 0, 'message': result}




