"""


1. Создание чата
2. Удаление чата
3. Достать все чаты пользователя
4. Достать определенный чат пользователей
5. Добавить участников чата
6. Выйти из чата
7. Получение участников чата
8. Проверка на состояние в чате




"""


from database import get_db
from database.models import Chat, ChatMember



def create_chat_db(type_chat):
    db = next(get_db())
    new_chat = Chat(type_chat=type_chat)
    db.add(new_chat)
    db.commit()
    return True

def delete_chat_db(chat_id):
    db = next(get_db())
    exact_chat = db.query(Chat).filter_by(chat_id=chat_id).first()
    if exact_chat:
        db.delete(exact_chat)
        db.commit()
        return True
    return False

# Достаем все чаты пользователя
def get_all_user_chats_db(user_id):
    db = next(get_db())
    user_chats = db.query(ChatMember).filter_by(user_id=user_id).all() # Возращается обьект из ChatMember
    if not user_chats:
        return []

    chat_ids = [cm.chat_id for cm in user_chats] # Достаем переменную chat_id для вывода всех чатов
    all_user_chats = db.query(Chat).filter(Chat.chat_id.in_(chat_ids)).all() # Т.к у нас список, используем filter,
    # и достаем чаты по айди из списка chat_ids
    return all_user_chats



def create_chat_member_db(chat_id, user_id):
    db = next(get_db())
    new_member = ChatMember(chat_id=chat_id, user_id=user_id)
    db.add(new_member)
    db.commit()
    return True


def leave_from_chat_db(chat_id, user_id):    # Для того чтоб пользователь мог выйти из чата
    db = next(get_db())
    exact_user = db.query(ChatMember).filter_by(chat_id=chat_id, user_id=user_id).first()
    if exact_user:
        db.delete(exact_user)
        db.commit()
        return True
    return False



def get_chat_member_db(chat_id):
    db = next(get_db())
    exact_users = db.query(ChatMember).filter_by(chat_id=chat_id).all()
    if exact_users:
        return exact_users
    return False


def check_user_db(chat_id, user_id): # Проверка на состояние в чате
    db = next(get_db())
    exact_user = db.query(ChatMember).filter_by(chat_id=chat_id, user_id=user_id).first()
    if exact_user:
        return True
    return False




def get_all_or_exact_chat_db(user_id, chat_id):
    db = next(get_db())
    exact_chat = db.query(ChatMember).filter_by(user_id=user_id, chat_id=chat_id).first()
    if exact_chat:
        return exact_chat
    return False



