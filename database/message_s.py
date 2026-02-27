"""


1. Создание сообщения
2. Получение всех сообщений определенного чата
3. Удаление одного или всех сообщений
4. Изменение сообщения




"""



from database import get_db
from database.models import Message


def create_message_db(chat_id, sender_id, text, image_path = None):
    db = next(get_db())
    new_message = Message(chat_id=chat_id, sender_id=sender_id, text=text, image_path=image_path)
    db.add(new_message)
    db.commit()
    return True



def get_all_message_db(chat_id):
    db = next(get_db())
    all_messages = db.query(Message).filter_by(chat_id=chat_id).all()
    if all_messages:
        return all_messages
    return False


def delete_exact_messages_db(chat_id, mid):
    db = next(get_db())
    exact_messages = db.query(Message).filter_by(chat_id = chat_id, mid=mid).all()
    if exact_messages:
        db.delete(exact_messages)
        db.commit()
        return True
    return False


def update_message_db(mid, chat_id, sender_id, new_info):
    db = next(get_db())
    exact_message = db.query(Message).filter_by(chat_id=chat_id, mid=mid, sender_id=sender_id).first()
    if exact_message:
        exact_message.text = new_info
        db.commit()
        return True
    return False


def check_message(mid, chat_id): # Проверка на существование сообщения
    db = next(get_db())
    exact_message = db.query(Message).filter_by(chat_id=chat_id, mid=mid).first()
    if exact_message:
        return True
    return False



def delete_all_messages_db(chat_id):
    db = next(get_db())
    all_messages = db.query(Message).filter_by(chat_id=chat_id).all()
    if all_messages:
        db.delete(all_messages)
        db.commit()
        return True
    return False


