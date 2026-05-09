from fastapi import FastAPI
from sqlalchemy.orm import Session
from fastapi.middleware.cors import CORSMiddleware
from src.db import SessionLocal
from src.models import Contact, Reminder
from src.schemas import ContactCreate, ReminderCreate

app = FastAPI()

# -----------------------------------
# DATABASE SESSION
# -----------------------------------

def get_db():

    db = SessionLocal()

    try:
        yield db

    finally:
        db.close()

# -----------------------------------
# HOME
# -----------------------------------

@app.get("/")
def home():

    return {
        "message": "Email Automation API Running"
    }

# -----------------------------------
# CREATE CONTACT
# -----------------------------------

@app.post("/contacts")
def create_contact(contact: ContactCreate):

    db = SessionLocal()

    new_contact = Contact(
        name=contact.name,
        email=contact.email
    )

    db.add(new_contact)

    db.commit()

    db.refresh(new_contact)

    db.close()

    return {
        "status": "Contact Added",
        "id": new_contact.id
    }

# -----------------------------------
# GET CONTACTS
# -----------------------------------

@app.get("/contacts")
def get_contacts():

    db = SessionLocal()

    contacts = db.query(Contact).all()

    db.close()

    return contacts

# -----------------------------------
# CREATE REMINDER
# -----------------------------------

@app.post("/reminders")
def create_reminder(reminder: ReminderCreate):

    db = SessionLocal()

    new_reminder = Reminder(
        name=reminder.name,
        reminder_date=reminder.reminder_date,
        message_type=reminder.message_type
    )

    db.add(new_reminder)

    db.commit()

    db.refresh(new_reminder)

    db.close()

    return {
        "status": "Reminder Added",
        "id": new_reminder.id
    }

# -----------------------------------
# GET REMINDERS
# -----------------------------------

@app.get("/reminders")
def get_reminders():

    db = SessionLocal()

    reminders = db.query(Reminder).all()

    db.close()

    return reminders
app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
import pandas as pd

@app.post("/create-reminder")
def create_reminder(data: dict):

    reminder = {
        "name": data["name"],
        "email": data["email"],
        "title": data["title"],
        "date": data["date"],
        "time": data["time"]
    }

    df = pd.DataFrame([reminder])

    df.to_csv(
        "data/reminders.csv",
        mode='a',
        header=False,
        index=False
    )

    return {
        "message": "Reminder Saved Successfully"
    }