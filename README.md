# Job Portal Web Application

A simple Job Portal Web Application developed using **Python and Django**. It allows users to register, log in, search for available jobs, view job details, and apply for jobs. Administrators can manage job listings and view applications.

## Features

### User Module
- User Registration
- User Login and Logout
- View available job listings
- View job details
- Search jobs by title or keywords
- Apply for jobs
- View My Applications

### Admin Module
- Admin Login
- Add new jobs
- Edit existing jobs
- Delete jobs
- Manage job listings
- View job applications

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Django | Web framework |
| HTML | Page structure |
| CSS | Styling |
| Bootstrap 5 | Responsive UI |
| SQLite | Database |
| Django Authentication | User authentication |

## Project Structure

```text
JobPort/
│
├── jobs/
│   ├── migrations/
│   ├── templates/
│   ├── admin.py
│   ├── apps.py
│   ├── forms.py
│   ├── models.py
│   ├── urls.py
│   └── views.py
│
├── jobportal/
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
│
├── db.sqlite3
├── manage.py
└── README.md
```

*Note: The structure above is an example. Your actual project may have additional files or different folder names.*

## Installation and Setup

### 1. Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

Navigate to the project folder:

```bash
cd JobPort
