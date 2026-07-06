# School Attendance Management System

A Flask-based REST API for managing school attendance, classes, students, and teachers. This application provides role-based access control to track student attendance, manage class information, and handle teacher administration.

## Stack

- **Language:** Python
- **Framework:** Flask
- **Database:** PostgreSQL (via psycopg2)
- **Notable Libraries:**
  - `Flask` — lightweight web framework for building the REST API
  - `psycopg2` — PostgreSQL database adapter
  - `PyJWT` — JWT token generation and verification
  - `bcrypt` — password hashing and verification

## How It's Organized

```
Project_School_Attendence_Management/
├── schoolapp.py              Main Flask application entry point
├── config.py                 Configuration settings
├── requirements.txt          Project dependencies
│
├── routes/                   HTTP endpoint definitions
│   ├── attendance_routes.py  Attendance management endpoints
│   ├── class_routes.py       Class management endpoints
│   ├── student_routes.py     Student management endpoints
│   ├── teacher_routes.py     Teacher management endpoints
│   └── login_routes.py       Authentication endpoints
│
├── controllers/              Request handlers and validation
│   ├── attendance_controller.py
│   ├── class_controller.py
│   ├── student_controller.py
│   └── teacher_controller.py
│
├── services/                 Business logic layer
│   ├── attendance_service.py    Attendance validation and logic
│   ├── class_service.py
│   ├── student_service.py
│   └── teacher_service.py
│
├── repositories/             Data access layer (database queries)
│   ├── attendance_repository.py
│   ├── class_repository.py
│   ├── student_repository.py
│   └── teacher_repository.py
│
├── database/                 Database configuration
│   └── connection.py         PostgreSQL connection setup
│
├── models/                   Data models (currently empty placeholders)
│   ├── attendance_model.py
│   ├── class_model.py
│   ├── student_model.py
│   └── teacher_model.py
│
└── utils/                    Utility functions
    └── auth.py               Authentication and authorization (JWT, bcrypt)
```

### How It Fits Together

Requests flow through the layered architecture:

1. **Routes** (`routes/`) — Accept HTTP requests and parse parameters
2. **Controllers** (`controllers/`) — Orchestrate the request, call services
3. **Services** (`services/`) — Implement business logic and validation (e.g., ensuring teachers can only mark attendance for their own class)
4. **Repositories** (`repositories/`) — Execute database queries via `database/connection.py`
5. **Database** — PostgreSQL stores persistent data

Authentication is handled via JWT tokens in the `utils/auth.py` module, which supports role-based access control (RBAC) for roles like "teacher" and "headmaster".

## How to Run It

### Prerequisites

- Python 3.7+
- PostgreSQL server running locally (or configure `database/connection.py`)
- pip (Python package manager)

### Setup

1. **Clone the repository:**
   ```bash
   git clone https://github.com/Benaniosam-hub/Project_School_Attendence_Management.git
   cd Project_School_Attendence_Management
   ```

2. **Create a virtual environment (recommended):**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure the database:**
   - Ensure PostgreSQL is running
   - Create a database named `school_management`
   - Update credentials in `database/connection.py` if needed (default: user=`postgres`, password=`0000`, port=`5432`)

5. **Run the application:**
   ```bash
   python schoolapp.py
   ```

   The API will be available at `http://localhost:5000`

### Test the API

Get the home endpoint:
```bash
curl http://localhost:5000/
```

Expected response:
```json
{
  "message": "School Management API is running."
}
```

### Available Endpoints

#### Authentication
- `POST /login` — Teacher login (returns JWT token)

#### Attendance Management
- `GET /attendance` — Retrieve attendance records (requires teacher or headmaster role)
- `POST /attendance` — Mark attendance for a student
- `PUT /attendance/<attendance_id>` — Update attendance (headmaster only)
- `DELETE /attendance/<attendance_id>` — Delete attendance (headmaster only)

#### Classes
- `GET /classes` — Retrieve all classes
- `POST /classes` — Create a new class
- And related endpoints

#### Students
- `GET /students` — Retrieve students
- `POST /students` — Add a new student
- And related endpoints

#### Teachers
- `GET /teachers` — Retrieve teachers
- `POST /teachers` — Add a new teacher
- And related endpoints

### Authentication

All protected endpoints require a JWT token in the `Authorization` header:

```bash
curl -H "Authorization: Bearer <your_token>" http://localhost:5000/attendance
```

## Development

### Project Structure Notes

- **Models directory** (`models/`) is currently a placeholder for future ORM/data structure definitions
- **Config** (`config.py`) is empty; consider adding environment configuration here
- **Requirements** (`requirements.txt`) needs to be populated with dependencies

### Security Considerations

⚠️ **Before deployment:**
- Replace hardcoded database credentials in `database/connection.py` with environment variables
- Update `SECURITY_KEY` in `utils/auth.py` to a strong, random value
- Enable HTTPS/SSL
- Set `debug=False` in production (`schoolapp.py` line 26)
- Implement input validation and sanitization

## License

Not specified. Add a LICENSE file if needed.

## Author

Created by [Benaniosam-hub](https://github.com/Benaniosam-hub)
