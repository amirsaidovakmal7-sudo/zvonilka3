from fastapi import APIRouter
from database.user_s import *


user_router = APIRouter(prefix='/user', tags=['User API'])


@user_router.post('/create_user')
async def create_user_api(username: str, email: str, password: str, name: str,
                           birthday: str = None):
    result = create_user_db(username=username, email=email, password=password, name=name,
                             birthday=birthday)
    return {'status': 1, 'message': result}


@user_router.delete('/delete_user')
async def delete_user_api(uid: int):
    result = delete_user_db(uid=uid)
    if result:
        return {'status': 1, 'message': result}
    return {'status': 0, 'message': result}

@user_router.put('/update_user')
async def update_user_api(uid: int, change_info: str, new_info: str):
    result = update_user_db(uid=uid, change_info=change_info, new_info=new_info)
    if result:
        return {'status': 1, 'message': result}
    return {'status': 0, 'message': result}

@user_router.get('/get_user_by_id')
async def get_user_by_id_api(uid: int):
    result = get_user_by_id_db(uid=uid)
    if result:
        return {'status': 1, 'message': result}
    return {'status': 0, 'message': result}


@user_router.get('/get_user_by_nickname')
async def get_user_by_nickname_api(username: str):
    result = get_user_by_nickname_db(username=username)
    if result:
        return {'status': 1, 'message': result}
    return {'status': 0, 'message': result}
