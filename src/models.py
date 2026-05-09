from sqlalchemy import Column, Integer, String
from src.db import Base

class Contact(Base):

    __tablename__ = "contacts"

    id = Column(Integer, primary_key=True, index=True)

    name = Column(String)

    email = Column(String, unique=True)


class Reminder(Base):

    __tablename__ = "reminders"

    id = Column(Integer, primary_key=True, index=True)

    name = Column(String)

    reminder_date = Column(String)

    message_type = Column(String)