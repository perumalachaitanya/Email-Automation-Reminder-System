from pydantic import BaseModel

class ContactCreate(BaseModel):

    name: str

    email: str


class ReminderCreate(BaseModel):

    name: str

    reminder_date: str

    message_type: str