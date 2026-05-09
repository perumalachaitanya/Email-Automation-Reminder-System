# 📧 Email Automation & Reminder System

A full-stack Email Automation & Reminder System built using Python, FastAPI, SMTP, Scheduler, and Next.js. This project automates reminder emails, schedules notifications, tracks delivery logs, and generates analytics reports through a modern dashboard interface.

---

# 🚀 Features

✅ Automated Email Scheduling  
✅ Reminder Management  
✅ SMTP Email Integration  
✅ FastAPI Backend  
✅ Next.js Frontend Dashboard  
✅ CSV-based Contact Storage  
✅ Real-time Scheduler System  
✅ Logging & Delivery Tracking  
✅ Analytics Report Generation  
✅ Modern SaaS UI Dashboard  

---

# 🏗️ Project Architecture

```text
Dashboard UI
      ↓
FastAPI Backend
      ↓
CSV Reminder Storage
      ↓
Scheduler Engine
      ↓
SMTP Email Sending
      ↓
Logs & Analytics Reports
```

---

# 🛠️ Tech Stack

## Frontend
- Next.js
- React
- Tailwind CSS

## Backend
- Python
- FastAPI

## Automation
- schedule
- smtplib
- pandas

## Database
- CSV Storage

---

# 📂 Folder Structure

```text
Email-Automation-Reminder-System/
│
├── api/
├── dashboard/
├── data/
├── logs/
├── outputs/
├── src/
├── images/
├── README.md
├── requirements.txt
├── .gitignore
└── .env.example
```

---

# ⚙️ Installation

## Clone Repository

```bash
git clone https://github.com/perumalachaitanya/Email-Automation-Reminder-System.git
```

## Create Virtual Environment

### Windows

```bash
python -m venv venv
venv\Scripts\activate
```

### Mac/Linux

```bash
python3 -m venv venv
source venv/bin/activate
```

---

# 📦 Install Dependencies

```bash
pip install -r requirements.txt
```

---

# 🔐 Environment Variables

Create `.env` file:

```env
EMAIL_ADDRESS=your_email@gmail.com
EMAIL_PASSWORD=your_app_password
SMTP_SERVER=smtp.gmail.com
SMTP_PORT=465
```

---

# ▶️ Run Backend

```bash
uvicorn api.app:app --reload
```

Backend:
```text
http://127.0.0.1:8000
```

---

# ▶️ Run Frontend

```bash
cd dashboard
npm install
npm run dev
```

Frontend:
```text
http://localhost:3000
```

---

# ▶️ Run Scheduler

```bash
python -m src.scheduler_system
```

---

# 📊 Features Demonstrated

- Automated email reminders
- SMTP integration
- Real-time scheduling
- CSV data handling
- Logging system
- Report generation
- Modern dashboard UI
- Full-stack integration

---

# 📸 Project Screenshots

## Dashboard UI

![Dashboard](images/dashboard1.png)

---

![Dashboard](images/dashboard2.png)

## Scheduler Running

![Scheduler](images/details.png)

## Email Received

![Email](images/email_output.png)

---

# 📈 Sample Workflow

```text
Create Reminder
      ↓
Save Reminder
      ↓
Scheduler Detects Time
      ↓
Email Sent Automatically
      ↓
Logs Updated
      ↓
Analytics Report Generated
```

---

# 🔥 Industry Relevance

This project simulates real-world automation systems used by:

- HR Teams
- Training Institutes
- Startups
- SaaS Platforms
- Productivity Applications
- Operations Teams
- Educational Platforms

---

# 🧠 Learning Outcomes

- FastAPI backend development
- SMTP email automation
- Scheduler systems
- Frontend dashboard development
- Logging and analytics
- API integration
- Full-stack workflow design

---

# 🚀 Future Improvements

- Database integration
- Authentication system
- Multi-user support
- Email templates
- Cloud deployment
- Real-time notifications
- Admin analytics dashboard

---

# 👨‍💻 Author

Developed by Chaitanya  
AI/ML Enthusiast | Full Stack Developer | Automation Builder
