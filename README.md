
# Django User Management System

A Django-based User Management System featuring authentication, user registration, CRUD operations, search functionality, pagination, and Role-Based Access Control (RBAC).

## Features

- User Login and Logout
- New User Registration
- Create, Read, Update and Delete (CRUD) operations
- Search users by username and email
- Pagination for user records
- Role-Based Access Control (RBAC)
- Staff-only user management
- Custom 403 Forbidden error page
- Conditional template rendering based on user permissions
- Django built-in User authentication system

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Django 6.1.4 | Web framework |
| Django REST Framework 3.18.3 | API framework dependency |
| HTML5 | Page structure |
| CSS3 | Styling |
| SQLite | Database |
| python-dotenv | Environment variable management |

## Project Structure

```text
myproject3/
│
├── myproject3/
│   ├── settings.py
│   ├── urls.py
│   ├── views.py
│   ├── asgi.py
│   └── wsgi.py
│
├── templates/
│   ├── login.html
│   ├── register.html
│   ├── home.html
│   ├── user_list.html
│   ├── update_user.html
│   ├── delete_user.html
│   └── 403.html
│
├── Project Images/
├── .env.example
├── .gitignore
├── manage.py
├── requirements.txt
└── README.md
```

## Screenshots

### Login Page
![Login Page](Project%20Images/Atharv%20Login%20page%20.png)

### User Dashboard
![Dashboard](Project%20Images/Add%20New%20User.png)

### Registered Users
![Registered Users](Project%20Images/Registered%20Users.png)

### Search Functionality
![Search Feature](Project%20Images/Search%20Feature.png)

### Update User
![Update User](Project%20Images/Edit%20User%20Details%20.png)

### Delete User
![Delete User](Project%20Images/User%20Delete%20features%20.png)

### Access Denied (403)
![403 Forbidden](Project%20Images/403.png)

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/YOUR_REPOSITORY.git
cd YOUR_REPOSITORY
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the virtual environment

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 5. Configure environment variables

Copy `.env.example` to `.env`:

```powershell
Copy-Item .env.example .env
```

Generate a new Django secret key and place it in `.env`.

Example:

```env
SECRET_KEY=your-generated-secret-key
DEBUG=True
```

Never commit your actual `.env` file.

### 6. Apply database migrations

```bash
python manage.py migrate
```

### 7. Create an admin account

```bash
python manage.py createsuperuser
```

### 8. Start the development server

```bash
python manage.py runserver
```

Open your browser:

```text
http://127.0.0.1:8000/
```

Admin panel:

```text
http://127.0.0.1:8000/admin/
```

## Role-Based Access Control

The application separates permissions based on user roles:

- **Superuser / Staff:** Can access user management functionality.
- **Normal User:** Can log in and access the dashboard but cannot access staff-only user management pages.

Unauthorized access is handled through a custom HTTP 403 Forbidden page.

## Learning Outcomes

Through this project, I practised:

- Django authentication and authorization
- Django ORM and database operations
- CRUD application development
- Custom decorators and permission handling
- Query filtering using `Q` objects
- Pagination
- Django template rendering
- Environment variable configuration
- Git and GitHub version control

## Author

**Atharva Kachare**

- GitHub: [Atharvkachare](https://github.com/Atharvkachare)
- LinkedIn: [Atharv Kachare](https://linkedin.com/in/atharv-kachare-106325224/)

---

*Built as a hands-on Django backend learning project.*
