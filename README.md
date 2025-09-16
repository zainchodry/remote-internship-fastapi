# 🚀 Remote Internship & Project Management API (FastAPI)

A modern backend system built with **FastAPI** for managing **remote internships, projects, tasks, and applications**.  
It includes role-based access for **students** and **mentors**, project posting, application handling, task assignment, and real-time collaboration.

---

## ✨ Features
- 🔑 **JWT Authentication** (Register/Login with roles: Student, Mentor)
- 📂 **Project Management** (Create, Update, List, Delete projects)
- 📝 **Applications** (Apply to projects, upload resumes, cover letters)
- ✅ **Application Review** (Approve/Reject by mentors)
- 📌 **Task Management** (Assign tasks, submit work, review)
- 💬 **Messaging System** (Student ↔ Mentor chat)
- 🔔 **Notifications** (Get updates about applications, tasks)
- 📦 **File Uploads** (Resumes, Task submissions)

---

## 🛠️ Tech Stack
- **FastAPI** - Web framework
- **SQLAlchemy** - ORM for database
- **PostgreSQL / SQLite** - Database
- **JWT Authentication** - Secure login
- **Docker** - Containerization (optional)

---

## 📂 Project Structure
```
app/
 ┣ models/          # Database models (User, Project, Application, Task, Message)
 ┣ routes/          # API routes (auth, projects, applications, tasks, messages)
 ┣ utils/           # JWT handler, email, file storage utils
 ┣ database.py      # DB connection setup
 ┣ main.py          # FastAPI entrypoint
```

---

## 🚀 Getting Started

### 1️⃣ Clone the repo
```bash
git clone https://github.com/yourusername/remote-internship-fastapi.git
cd remote-internship-fastapi
```

### 2️⃣ Create virtual environment
```bash
python -m venv venv
source venv/bin/activate   # Linux/Mac
venv\Scripts\activate    # Windows
```

### 3️⃣ Install dependencies
```bash
pip install -r requirements.txt
```

### 4️⃣ Setup environment variables
Create a **.env** file in root:
```
DATABASE_URL=sqlite:///./internship.db
JWT_SECRET=your_jwt_secret
FILE_UPLOAD_DIR=uploads
```

### 5️⃣ Run migrations (if using Alembic)
```bash
alembic upgrade head
```

### 6️⃣ Start the server
```bash
uvicorn app.main:app --reload
```

---

## 📬 API Endpoints (Main)

### 🔑 Auth
- `POST /auth/register` → Register new user
- `POST /auth/login` → Login & get JWT token

### 📂 Projects
- `POST /projects/` → Create project (mentor only)
- `GET /projects/` → List all projects
- `GET /projects/{id}` → Get single project
- `PUT /projects/{id}` → Update project (mentor only)
- `DELETE /projects/{id}` → Delete project (mentor only)

### 📝 Applications
- `POST /applications/apply/{project_id}` → Apply to project (student)
- `GET /applications/project/{project_id}` → List applications (mentor)
- `PUT /applications/{id}/status` → Approve/Reject application (mentor)
- `GET /applications/me` → View my applications (student)

### 📌 Tasks
- `POST /tasks/` → Create task (mentor)
- `GET /tasks/project/{id}` → List project tasks
- `POST /tasks/{id}/submit` → Submit task (student)
- `PUT /tasks/{id}/review` → Review task (mentor)

### 💬 Messaging
- `POST /messages/send` → Send message
- `GET /messages/me` → Get my messages

### 🔔 Notifications
- `GET /notifications/` → List notifications

---

## 🧪 Testing in Postman
1. Register → Login → Copy token.  
2. Use token in **Authorization → Bearer Token**.  
3. Test project creation, applications, tasks, and messaging.

---

## 📜 License
MIT License © 2025