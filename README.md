# Placement Portal Application
A role-based web application that streamlines campus recruitment by connecting students, companies and administrators on a single platform. 
## Overview
Placement Portal Application digitizes the campus placement process by providing dedicated dashboards for students, recruiters and administrators. The system manages company registrations, placement drives, applications, eligibility checks, and recruitment workflows from a centralized platform.
## Key Highlights
- Role-Based Access Control (Admin, Company, Student)
- Automated eligibility verification using CGPA criteria
- Placement drive approval workflow 
- Resume upload and application tracking 
- Responsive Bootstrap interface
## Features
### Student
- Register and create student profile
- Upload resume in PDF format
- Browse approved placement drives
- Apply to eligible opportunities
- Track application status
### Company 
- Register and create company profile 
- Create and manage placement drives
- Define eligibility criteria and compensation details
- Review student applications
- Update candidate status
### Administrator
- Manage student, company, and placement drives 
- Approve or reject company registrations
- Approve or reject placement drives
- Monitor platform activity through dashboard analytics
- Blacklist users when required
## Technology Stack
| Layer          | Technology                     |
| -------------- | ------------------------------ |
| Backend        | Python, Flask                  |
| Database       | SQLite, SQLAlchemy             |
| Authentication | Flask-Login                    |
| Frontend       | HTML, Bootstrap                |
| Templating     | Jinja2                         |
| Architecture   | MVC                            |
## Application Workflow

```text
Student  ──────────┐
                   │
Company ───────────┼──> Flask Application ───> SQLite Database
                   │
Admin ─────────────┘
```
## Project Structure

```text
placement-portal-app/
│
├── app.py
├── models.py
├── requirements.txt
│
├── routes/
│   ├── auth.py
│   ├── admin.py
│   ├── company.py
│   └── student.py
│
├── templates/
├── static/
│   └── resumes/
│
└── instance/
```
## Installation
```bash
git clone <repository-url>
cd Placement-portal-app
python -m venv myvenv 
myvenv\Scripts\activate
pip install -r requirements.txt
python app.py
```
## Security
- Session-based authentication
- Role-based access control
- Route protection using Flask-Login
- User blacklisting support 
