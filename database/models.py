"""


User
id
name
username
password
birthday
reg_date



Profile
uid
user_name
user_nickname
user_photo
user_birthday


Chat
id
type
participants_id





SendMessage
id
chat_id
sender_id
user_name
text
reg_date


SendMessage_photo
id
sender_id
user_name
chat_id
photo_path
reg_date


Contact
name
user_name



Chat_participsnts
chat_id
uid





"""

from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, Text
from sqlalchemy.orm import relationship
from datetime import datetime
from database import Base


class User(Base):
    __tablename__ = "users"

    uid = Column(Integer, primary_key=True)
    username = Column(String, unique=True, nullable=False, index=True)
    email = Column(String, unique=True, nullable=False, index=True)
    password = Column(String, nullable=False)
    name = Column(String, nullable=False)
    photo = Column(String, nullable=True)
    birthday = Column(String, nullable=True)
    created_at = Column(DateTime, default=datetime.now())


class Chat(Base):
    __tablename__ = "chats"

    chat_id = Column(Integer, primary_key=True)
    type_chat = Column(String, nullable=True)
    created_at = Column(DateTime, default=datetime.now())


class ChatMember(Base):
    __tablename__ = "chat_members"

    chat_id = Column(Integer, ForeignKey("chats.chat_id"), primary_key=True)
    user_id = Column(Integer, ForeignKey("users.uid"), primary_key=True)
    user_fk = relationship("User", lazy="subquery")
    chat_fk = relationship("Chat", lazy="subquery")


class Message(Base):
    __tablename__ = "messages"

    mid = Column(Integer, primary_key=True)
    chat_id = Column(Integer, ForeignKey("chats.chat_id"), nullable=False, primary_key=True)
    sender_id = Column(Integer, ForeignKey("users.uid"), nullable=False, primary_key=True)
    text = Column(Text, nullable=True)
    image_path = Column(String, nullable=True)
    created_at = Column(DateTime, default=datetime.now())
    sender_fk = relationship("User", lazy="subquery")
    chat_fk = relationship("Chat", lazy="subquery")


class Contact(Base):
    __tablename__ = "contacts"

    user_id = Column(Integer, ForeignKey("users.uid"), primary_key=True)
    contact_id = Column(Integer, ForeignKey("users.uid"), primary_key=True)
    created_at = Column(DateTime, default=datetime.now())
    user_fk = relationship("User", foreign_keys=[user_id])
    contact_fk = relationship("User", foreign_keys=[contact_id])