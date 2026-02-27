"""

1. Создание контакта
2. Удаление контакта
3. Изменение данных контакта
4. Получение всех контактов определенного пользователя



"""


from database import get_db
from database.models import Contact



def create_contact_db(user_id, contact_id):
    db = next(get_db())
    new_contact = Contact(user_id=user_id, contact_id=contact_id)
    db.add(new_contact)
    db.commit()
    return True


def delete_contact_db(user_id, contact_id):
    db = next(get_db())
    exact_cantact = db.query(Contact).filter_by(user_id=user_id, contact_id=contact_id).first()
    if exact_cantact:
        db.delete(exact_cantact)
        db.commit()
        return True
    return False



def get_user_contacts_db(user_id, contact_id = 0):
    db = next(get_db())
    if contact_id:
        exact_contact = db.query(Contact).filter_by(user_id=user_id, contact_id=contact_id).first()
        if exact_contact:
            return exact_contact
        return False
    all_contacts = db.query(Contact).filter_by(user_id=user_id).all()
    return all_contacts







