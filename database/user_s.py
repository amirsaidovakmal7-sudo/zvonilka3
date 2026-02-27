"""

1. Создание пользователя
2. Удаление
3. Изменение данных пользователя
4. Достать поьзователя по айди
5. Достать пользователя по никнейму(для поиска люде  в мессенджере)



"""

from database import get_db
from database.models import User


def create_user_db(username, email, password, name, birthday):
    db = next(get_db())
    new_user = User(username=username, email=email, password=password, name=name,
                     birthday=birthday)
    db.add(new_user)
    db.commit()
    return True



def delete_user_db(uid):
    db = next(get_db())
    exact_user = db.query(User).filter_by(uid=uid).first()
    if exact_user:
        db.delete(exact_user)
        db.commit()
        return True
    return False


def update_user_db(uid, change_info, new_info):
    db = next(get_db())
    exact_user = db.query(User).filter_by(uid=uid).first()
    if exact_user:
        if change_info == 'username':
            exact_user.username = new_info
        elif change_info == 'email':
            exact_user.email = new_info
        elif change_info == 'password':
            exact_user.password = new_info
        elif change_info == 'name':
            exact_user.name = new_info
        elif change_info == 'photo':
            exact_user.photo = new_info
        elif change_info == 'birthday':
            exact_user.birthday = new_info
        db.commit()
        return True
    return False


def get_user_by_id_db(uid):
    db = next(get_db())
    exact_user = db.query(User).filter_by(uid=uid).first()
    if exact_user:
        return exact_user
    return False


def get_user_by_nickname_db(username):
    db = next(get_db())
    exact_user = db.query(User).filter_by(username=username).first()
    if exact_user:
        return exact_user
    return False




def verify_password(password, password_db):
    return password == password_db

