# 🎓 School Attendance Management System

A backend REST API for managing school classes, teachers, students, and attendance using **Python, Flask, PostgreSQL, JWT Authentication, and Repository Pattern**.

This project demonstrates a clean backend architecture following the **Route → Controller → Service → Repository** design pattern with **Role-Based Access Control (RBAC)** and **JWT Authentication**.

---

# Features

## Authentication

- JWT Login Authentication
- Password Hashing using bcrypt
- Secure Bearer Token Authorization
- Role-Based Access Control (RBAC)

---

## Headmistress Module

- Login
- View all teachers
- View all students
- View all classes
- View all attendance
- Update attendance records
- Soft delete records

---

## Teacher Module

- Login
- View assigned class
- Mark attendance for assigned students only
- View attendance of assigned class
- Cannot mark attendance for other classes

---

## Student Module

- Add Student
- Get Student
- Get All Students
- Update Student
- Soft Delete Student

---

## Class Module

- Add Class
- Get Class
- Get All Classes
- Update Class
- Soft Delete Class

---

## Teacher Module

- Add Teacher
- Get Teacher
- Get All Teachers
- Update Teacher
- Soft Delete Teacher

---

## Attendance Module

- Mark Attendance
- View Attendance
- Teacher-Class Validation
- Attendance Session (Morning / Afternoon)
- Attendance Status (Present / Absent)
- Remarks Support

---

# Tech Stack

| Technology | Usage |
|------------|------|
| Python 3 | Programming Language |
| Flask | REST API Framework |
| PostgreSQL | Database |
| psycopg2 | PostgreSQL Driver |
| JWT | Authentication |
| bcrypt | Password Hashing |
| Postman | API Testing |
| Git | Version Control |
| GitHub | Source Code Hosting |

---

# Project Architecture

```
Client (Postman)

        │

        ▼

Routes

        │

        ▼

Controllers

        │

        ▼

Services

        │

        ▼

Repositories

        │

        ▼

PostgreSQL Database
```

---

# Project Structure

```
school_management/

│

├── controllers/

├── repositories/

├── routes/

├── services/

├── database/

├── utils/

├── config.py

├── schoolapp.py

├── requirements.txt

└── README.md
```

---

# Folder Description

## routes/

Defines all REST API endpoints.

Example:

- Login Routes
- Teacher Routes
- Student Routes
- Class Routes
- Attendance Routes

---

## controllers/

Receives requests from Routes and forwards them to the Service layer.

Responsible for:

- Reading request data
- Calling business logic
- Returning API responses

---

## services/

Contains all business logic.

Examples:

- Teacher can mark only their own class attendance.
- Validate teacher role.
- Validate JWT user.
- Validate student belongs to teacher's class.

---

## repositories/

Responsible for database operations.

Examples:

- INSERT
- UPDATE
- DELETE
- SELECT

No business logic is written here.

---

## database/

Contains PostgreSQL connection.

Responsible for:

- Opening connection
- Returning cursor
- Closing connection

---

## utils/

Contains reusable helper modules.

Examples:

- JWT Authentication
- Password Hashing
- Helper Functions

---

# Database Schema

## teachers

| Column |
|---------|
| teacher_id |
| teacher_name |
| username |
| password |
| email |
| phone |
| role |
| is_active |

---

## students

| Column |
|---------|
| student_id |
| student_name |
| gender |
| date_of_birth |
| class_id |
| is_active |

---

## classes

| Column |
|---------|
| class_id |
| class_name |
| teacher_id |

---

## attendance

| Column |
|---------|
| attendance_id |
| student_id |
| teacher_id |
| attendance_date |
| session |
| status |
| remarks |

---

# Role Based Authorization

## Headmistress

✅ Login

✅ View all teachers

✅ View all students

✅ View all classes

✅ View all attendance

✅ Update attendance

---

## Teacher

✅ Login

✅ Mark attendance

✅ View assigned class attendance

❌ Cannot mark attendance for another class

❌ Cannot modify another teacher's records

---

# Attendance Validation

Before attendance is recorded, the system verifies:

- Teacher exists
- Student exists
- Teacher is assigned to a class
- Student belongs to teacher's class
- JWT token is valid

Only after all validations pass is attendance stored.

---

# API Endpoints

## Authentication

```
POST /login
```

---

## Teachers

```
POST   /teachers

GET    /teachers

GET    /teachers/<teacher_id>

PUT    /teachers/<teacher_id>

DELETE /teachers/<teacher_id>
```

---

## Students

```
POST   /students

GET    /students

GET    /students/<student_id>

PUT    /students/<student_id>

DELETE /students/<student_id>
```

---

## Classes

```
POST   /classes

GET    /classes

GET    /classes/<class_id>

PUT    /classes/<class_id>

DELETE /classes/<class_id>
```

---

## Attendance

```
POST   /attendance

GET    /attendance

PUT    /attendance/<attendance_id>

DELETE /attendance/<attendance_id>
```

---

# Running the Project

## Clone Repository

```bash
git clone https://github.com/Benaniosam-hub/Project_School_Attendence_Management.git
```

---

## Navigate

```bash
cd Project_School_Attendence_Management
```

---

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Configure PostgreSQL

Update your PostgreSQL credentials inside:

```
config.py
```

---

## Run Flask Server

```bash
python schoolapp.py
```

Server runs on

```
http://127.0.0.1:5000
```

---

# API Testing

All APIs were tested using:

- Postman

Authorization Header

```
Authorization: Bearer <JWT_TOKEN>
```

---

# Design Principles

This project follows:

- Repository Pattern
- Separation of Concerns
- Layered Architecture
- RESTful API Design
- Role-Based Authorization
- JWT Authentication
- Clean Code Practices

---

# Future Improvements

- Parent Module
- Dashboard Analytics
- Monthly Attendance Reports
- Attendance Percentage
- Excel Export
- PDF Reports
- Email Notifications
- Swagger/OpenAPI Documentation
- Unit Testing
- Docker Deployment

---

# Author

**Benaniosam**

Backend Developer

GitHub:

https://github.com/Benaniosam-hub

LinkedIn:

https://www.linkedin.com/in/benaniosam-s-636ba51b8/

---

# License

This project is developed for educational and portfolio purposes.

MIT License.
