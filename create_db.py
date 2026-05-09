from src.db import engine
from src.models import Base

print("Creating Database Tables...")

Base.metadata.create_all(bind=engine)

print("Database Created Successfully")