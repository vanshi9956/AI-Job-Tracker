AI Job Tracker 🚀

A modern web application to consolidate and manage all your job applications in one centralized platform. Track applications, monitor their status, and gain insights into your job search journey.

Project Overview

AI Job Tracker is a full-stack application built with FastAPI and SQLAlchemy that helps job seekers maintain an organized record of all their job applications. This application enables users to view, add, and track job applications across multiple companies.

Features

✨ Core Features:

📋 View all applied jobs in a tabular format
➕ Add new job applications with company, role, location, salary, and status
📊 Dashboard with job application statistics
🎨 Responsive UI built with Bootstrap 5
🔒 Secure cloud database connection using TiDB Cloud
Tech Stack
Component	Technology
Backend Framework	FastAPI
ORM	SQLAlchemy
Database	TiDB Cloud (MySQL Compatible)
Frontend	HTML5, Bootstrap 5, Jinja2 Templates
Database Driver	PyMySQL
Project Structure
project/
├── main.py              # FastAPI application & routes
├── models.py            # SQLAlchemy ORM models
├── db.py                # Database configuration & engine
├── index.html           # Home page with statistics
├── jobs.html            # Jobs list display page
├── add_job.html         # Add new job form
└── README.md            # Project documentation
Installation & Setup
Prerequisites
Python 3.8 or higher
pip (Python package manager)
TiDB Cloud account or MySQL database
Step 1: Clone/Download Project
bash
cd your-project-directory
Step 2: Install Dependencies
bash
pip install fastapi uvicorn sqlalchemy pymysql python-multipart jinja2
Step 3: Configure Database

Edit db.py and replace the DATABASE_URL with your TiDB Cloud credentials:

python
DATABASE_URL = "mysql+pymysql://username:password@host:port/database?ssl_ca=path/to/cert"

Note: Ensure your SSL certificate path is correct for secure connections.

Step 4: Run the Application
bash
uvicorn main:app --reload

The application will be available at http://localhost:8000

Project File Descriptions
models.py

Defines the Job model with the following fields:

id - Primary key (Integer)
company - Company name (String, max 50 characters)
role - Job role/position (String, max 100 characters)
location - Job location (String, max 50 characters)
salary - Annual salary (Integer)
status - Application status (String, max 50 characters)
main.py

Contains FastAPI routes:

GET / - Home page with dashboard
GET /jobs - Display all job applications
GET /add_job - Add new job application form
db.py

Handles database configuration:

SQLAlchemy engine creation
Session management
SSL/TLS connection setup
Database table creation
Template Files
index.html - Home dashboard with statistics cards
jobs.html - Table display of all applications
add_job.html - Form for adding new jobs (under development)
Current Status

✅ Completed:

Database models and configuration
Home page with navigation
Jobs listing page with responsive table
Bootstrap styling

🔄 In Progress:

Add job form functionality
Job editing and deletion
Analytics and statistics dashboard

📋 Planned Features:

User authentication & authorization
Advanced filtering and sorting
Email notifications for status updates
Export job data to CSV/PDF
Interview reminders and notes
Database Schema
sql
CREATE TABLE jobs (
    id INT PRIMARY KEY AUTO_INCREMENT,
    company VARCHAR(50),
    role VARCHAR(100),
    location VARCHAR(50),
    salary INT,
    status VARCHAR(50)
);
API Endpoints
Method	Endpoint	Description
GET	/	Home page
GET	/jobs	View all jobs
GET	/add_job	Add job form (implementation pending)
Error Handling

The application includes proper error handling:

Database connection pooling with pool_pre_ping=True
Try-catch blocks in routes for graceful error management
SSL certificate verification for secure connections
Configuration Notes

Important: The database credentials in db.py contain sensitive information. For production:

Use environment variables instead of hardcoded credentials
Store SSL certificates securely
Implement proper access controls
Future Enhancements
Authentication System - User login/registration
CRUD Operations - Full create, read, update, delete functionality
Analytics Dashboard - Status-wise job breakdown and insights
Email Integration - Application reminders and notifications
Job Recommendations - AI-powered job suggestions
Mobile App - React Native or Flutter app
Contributing

Contributions are welcome! To contribute:

Create a feature branch
Make your changes
Test thoroughly
Submit a pull request
License

This project is open source and available for educational purposes.
