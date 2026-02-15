# Digital Community Issue Reporting System

A backend platform that enables residents to report community issues (such as broken streetlights, water leaks, potholes, or damaged infrastructure) while allowing workers and administrators to manage, assign, and resolve them efficiently.  
This project is built as part of the **ALX Backend Capstone Project**.

---

## 📌 Overview

Many communities—especially in African cities—struggle with slow, manual, and inefficient issue‑reporting processes.  
This system provides a **simple digital channel** for residents to report issues and for local authorities to manage them through a structured workflow.

The project focuses on:

- Clean backend architecture  
- Role‑based access control  
- Issue lifecycle management  
- Scalable API design  

---

## 🎯 Features (MVP)

### 👤 Residents
- Register & log in  
- Report issues with title, description, category, location, and optional photo  
- View status of submitted issues  

### 🛠️ Workers
- View assigned issues  
- Update issue status (In Progress, Resolved)  
- Upload proof of resolution  

### 🏛️ Admins
- View all issues  
- Assign issues to workers  
- Manage categories & workers  
- View basic analytics  

---

## 🛠️ Tech Stack

- **Python 3**
- **Django**
- **Django REST Framework**
- **PostgreSQL** (SQLite during early development)
- **JWT Authentication** (planned)
- **Cloud Deployment** (Render/Railway — planned)

---

## 📂 Project Structure

community_issues/
│
├── community_issues/       # Project settings & URLs
├── users/                  # Custom User model + authentication
├── issues/                 # Issue reporting, CRUD, status updates
├── assignments/            # Worker assignments & workflow
│
├── manage.py
└── README.md


---

## 🗄️ Database Models

### **User**
- Custom user model  
- Roles: `resident`, `worker`, `admin`  

### **Issue**
- Title, description, category, location, photo  
- Status: Pending → In Progress → Resolved  
- Created by (FK → User)  

### **Assignment**
- Issue (One‑to‑One)  
- Worker (FK → User)  
- Assigned & completed timestamps  

---

## 🔌 API Endpoints (Planned)

### **Authentication**
| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/api/auth/register/` | Register new user |
| POST | `/api/auth/login/` | Login & receive token |

### **Issues**
| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/issues/` | List all issues |
| POST | `/api/issues/` | Create issue |
| GET | `/api/issues/<id>/` | Retrieve issue |
| PUT | `/api/issues/<id>/` | Update issue |
| DELETE | `/api/issues/<id>/` | Delete issue |

### **Assignments**
| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/api/issues/<id>/assign/` | Assign issue to worker |
| PUT | `/api/assignments/<id>/update/` | Update assignment status |

### **Worker Dashboard**
| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/workers/assigned/` | Issues assigned to logged‑in worker |

### **Admin Analytics**
| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/admin/analytics/` | System analytics |

---

## 🚀 Current Progress (Capstone Part 3)

- Django project initialized  
- Apps created: `users`, `issues`, `assignments`  
- Custom User model implemented with role support  
- Core Issue & Assignment models created  
- DRF installed and configured  
- First API endpoint added (`/api/issues/`)  
- Repository structured and pushed to GitHub  

---

## 📅 Next Steps

- Implement authentication (register, login, JWT)  
- Add role‑based permissions  
- Build full Issue CRUD  
- Implement assignment workflow  
- Add worker dashboard endpoint  
- Add admin analytics  
- Write tests and prepare deployment  

---

## 👤 Author

**Yeabsira Amare Tibebu**  
ALX Backend Development Program  
Capstone Project — Digital Community Issue Reporting System
