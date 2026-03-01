# Digital Community Issue Reporting System

A full-stack web platform that enables residents to report community issues (such as broken streetlights, water leaks, potholes, or damaged infrastructure) while allowing workers and administrators to manage, assign, and resolve them efficiently.  
This project is built as part of the **ALX Backend Capstone Project**.

---

## 📌 Overview

Many communities—especially in African cities—struggle with slow, manual, and inefficient issue‑reporting processes.  
This system provides a **simple digital channel** for residents to report issues and for local authorities to manage them through a structured workflow with real-time status tracking.

The project focuses on:

- Clean backend architecture with Django REST Framework
- Role‑based access control (Resident, Worker, Admin)
- Complete issue lifecycle management
- Responsive frontend with Bootstrap 5
- Scalable API design with JWT authentication

---

## ✨ Features

### 👤 Residents
- Register & log in securely
- Report issues with title, description, category, location, and optional photo
- View status of submitted issues (Pending, In Progress, Resolved, Rejected)
- Track issue progress in real-time
- View detailed issue information

### 🛠️ Workers
- View issues assigned specifically to them
- Update issue status from "In Progress" to "Resolved"
- Add resolution notes and upload proof of resolution photos
- Track completed vs pending assignments

### 🏛️ Admins
- View all issues in the system
- Assign pending issues to available workers
- Monitor issue status across the community
- Manage users and categories

### 🔐 Authentication & Security
- JWT-based authentication
- Role-based permissions on all endpoints
- Secure password handling
- Session management with token storage

---

## 🛠️ Tech Stack

### Backend
- **Python 3.13**
- **Django 5.2** - Web framework
- **Django REST Framework** - API development
- **MySQL** - Database
- **JWT Authentication** - Token-based auth
- **Pillow** - Image processing

### Frontend
- **Bootstrap 5** - Responsive UI framework
- **jQuery** - DOM manipulation & AJAX
- **Font Awesome** - Icons
- **HTML5/CSS3** - Structure and styling

---

## 📂 Project Structure
community_issues/
│
├── community_issues/ # Project settings & URLs
│ ├── settings.py
│ ├── urls.py
│ └── wsgi.py
│
├── users/ # Custom User model + authentication
│ ├── models.py # User with role field
│ ├── views.py # Login/Register API views
│ ├── views_dashboard.py # Dashboard views
│ ├── serializers.py # User serializers
│ └── permissions.py # Custom role permissions
│
├── issues/ # Issue reporting & management
│ ├── models.py # Issue model with status tracking
│ ├── views.py # API views for issues
│ ├── views_html.py # HTML template views
│ ├── serializers.py # Issue serializers
│ └── urls.py # Issue API routes
│
├── assignments/ # Worker assignments & workflow
│ ├── models.py # Assignment model
│ ├── views.py # Assignment API views
│ ├── serializers.py # Assignment serializers
│ └── urls.py # Assignment API routes
│
├── templates/ # HTML templates
│ ├── base/
│ │ └── base.html # Base template
│ ├── dashboard/
│ │ └── home.html # Dashboard page
│ ├── issues/
│ │ ├── list.html # Issues list page
│ │ ├── detail.html # Issue detail page
│ │ └── create.html # Issue creation form
│ ├── registration/
│ │ ├── login.html # Login page
│ │ └── register.html # Registration page
│ └── worker/
│ └── assignments.html # Worker assignments page
│
├── static/ # Static files
│ ├── css/
│ │ └── style.css # Custom styles
│ └── js/
│ └── main.js # JavaScript functionality
│
├── media/ # User uploaded files
│ ├── issues/ # Issue photos
│ └── profiles/ # Profile pictures
│
├── manage.py
└── README.md


---

## 🗄️ Database Schema

### **User Model**
| Field | Type | Description |
|-------|------|-------------|
| id | PK | Primary key |
| username | CharField | Unique username |
| email | EmailField | User email |
| password | CharField | Hashed password |
| role | CharField | resident/worker/admin |
| phone_number | CharField | Contact number |
| address | TextField | Physical address |
| profile_picture | ImageField | Optional profile photo |
| created_at | DateTime | Account creation date |
| updated_at | DateTime | Last update |

### **Issue Model**
| Field | Type | Description |
|-------|------|-------------|
| id | PK | Primary key |
| title | CharField | Issue title |
| description | TextField | Detailed description |
| category | CharField | streetlight/water_leak/trash/pothole/etc |
| location | CharField | Issue location |
| latitude | Decimal | GPS latitude (optional) |
| longitude | Decimal | GPS longitude (optional) |
| photo | ImageField | Issue photo |
| status | CharField | pending/in_progress/resolved/rejected |
| created_by | FK (User) | Resident who reported |
| created_at | DateTime | Report timestamp |
| updated_at | DateTime | Last status update |

### **Assignment Model**
| Field | Type | Description |
|-------|------|-------------|
| id | PK | Primary key |
| issue | OneToOne (Issue) | The assigned issue |
| worker | FK (User) | Worker assigned |
| assigned_by | FK (User) | Admin who assigned |
| assigned_at | DateTime | Assignment timestamp |
| completed_at | DateTime | Completion timestamp |
| notes | TextField | Assignment instructions |
| resolution_notes | TextField | Worker's resolution notes |
| resolution_photo | ImageField | Proof of resolution |

---

## 🔌 API Endpoints

### **Authentication**
| Method | Endpoint | Description | Access |
|--------|----------|-------------|--------|
| POST | `/api/auth/register/` | Register new user | Public |
| POST | `/api/auth/login/` | Login & receive token | Public |
| GET | `/api/auth/profile/` | Get user profile | Authenticated |

### **Issues**
| Method | Endpoint | Description | Access |
|--------|----------|-------------|--------|
| GET | `/api/issues/` | List issues (filtered by role) | Authenticated |
| POST | `/api/issues/` | Create new issue | Residents |
| GET | `/api/issues/<id>/` | Retrieve issue details | Authenticated |
| PUT | `/api/issues/<id>/` | Update issue | Creator/Admin |
| DELETE | `/api/issues/<id>/` | Delete issue | Admin only |
| PATCH | `/api/issues/<id>/status/` | Update status | Worker/Admin |

### **Assignments**
| Method | Endpoint | Description | Access |
|--------|----------|-------------|--------|
| POST | `/api/issues/<id>/assign/` | Assign issue to worker | Admin only |
| GET | `/api/assignments/<id>/` | Get assignment details | Authenticated |
| PATCH | `/api/assignments/<id>/update/` | Update with resolution | Assigned worker |
| GET | `/api/assignments/worker/assigned/` | Get worker's assignments | Worker only |

### **Frontend Routes**
| URL | Description | Access |
|-----|-------------|--------|
| `/` | Dashboard | Authenticated |
| `/dashboard/` | Dashboard | Authenticated |
| `/login/` | Login page | Public |
| `/register/` | Registration page | Public |
| `/profile/` | User profile | Authenticated |
| `/issues/` | View all issues | Authenticated |
| `/issues/create/` | Report new issue | Residents |
| `/issues/<id>/` | Issue details | Authenticated |
| `/worker/assignments/` | Worker dashboard | Workers only |

---

## 🚀 Installation & Setup

### Prerequisites
- Python 3.8+
- MySQL
- pip (Python package manager)

### Step 1: Clone the Repository
```bash
git clone https://github.com/yourusername/community-issues.git
cd community-issues

Step 2: Create Virtual Environment

python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

Step 3: Install Dependencies
pip install django djangorestframework django-cors-headers Pillow mysqlclient python-dotenv djangorestframework-simplejwt drf-yasg django-filter

Step 4: Configure Environment Variables
Create a .env file in the project root:

# Django Settings
SECRET_KEY=your-secret-key-here
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1

# Database Configuration
DB_NAME=community_issues_db
DB_USER=root
DB_PASSWORD=yourpassword
DB_HOST=localhost
DB_PORT=3306

Step 5: Create MySQL Database
CREATE DATABASE community_issues_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;

Step 6: Run Migrations
python manage.py makemigrations users
python manage.py makemigrations issues
python manage.py makemigrations assignments
python manage.py migrate

Step 7: Create Superuser
python manage.py createsuperuser

Step 8: Run Development Server
python manage.py runserver

Visit http://127.0.0.1:8000/ to access the application.

🎯 How to Use
For Residents
Register a new account with role "Resident"

Log in to your dashboard

Click "Report Issue" to submit a new issue

Fill in the details and upload a photo

Track your issue status on the dashboard

For Workers
Register or be assigned as a worker by admin

Log in and go to "My Assignments"

View issues assigned to you

Click "Resolve" when work is complete

Add resolution notes and photos

Submit to mark as "Resolved"

For Admins
Log in with admin credentials

View all issues in the system

Click on any pending issue

Select a worker from dropdown

Click "Assign to Worker"

Monitor resolution progress