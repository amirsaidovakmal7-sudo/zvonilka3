from fastapi import APIRouter
from database.contact_s import *


contact_router = APIRouter(prefix='/contact', tags=['Contact API'])

@contact_router.post('/create_contact')
async def create_contact_api(user_id: int, contact_id: int):
    result = create_contact_db(user_id=user_id, contact_id=contact_id)
    return {'status': 1, 'message': result}



@contact_router.delete('/delete_contact')
async def delete_contact_api(user_id: int, contact_id: int):
    result = delete_contact_db(user_id=user_id, contact_id=contact_id)
    if result:
        return {'status': 1, 'message': result}
    return {'status': 0, 'message': result}




@contact_router.get('/get_contact')
async def get_contact_api(user_id: int, contact_id: int = 0):
    result = get_user_contacts_db(user_id=user_id, contact_id=contact_id)
    if result:
        return {'status': 1, 'message': result}
    return {'status': 0, 'message': result}


