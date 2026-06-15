# Python PostgreSQL CRUD Application

A simple command-line CRUD (Create, Read, Update, Delete) application built using Python and PostgreSQL.

This project was created as part of my backend development comeback journey to strengthen database fundamentals, PostgreSQL integration, and Python backend architecture.

## Features

* Create Users
* Read Users
* Search Users
* Update User Email
* Delete Users
* Case-insensitive User Search
* Partial Name Search
* Input Validation
* Duplicate Email Handling
* Environment Variable Configuration (.env)
* PostgreSQL Integration using psycopg

## Tech Stack

* Python
* PostgreSQL
* psycopg
* python-dotenv
* Git & GitHub

## Project Structure

```text
postgres-learning/
│
├── main.py
├── crud.py
├── database.py
├── .env
├── .gitignore
└── README.md
```

## Database Schema

### users

| Column     | Type                |
| ---------- | ------------------- |
| user_id    | SERIAL PRIMARY KEY  |
| name       | VARCHAR(100)        |
| email      | VARCHAR(255) UNIQUE |
| created_at | TIMESTAMP           |

## Setup

### Clone Repository

```bash
git clone https://github.com/IamVishnuSivaprasadan/python-postgresql-crud.git
cd python-postgresql-crud
```

### Create Virtual Environment

```bash
python -m venv venv
```

### Activate Environment

Windows:

```bash
venv\Scripts\activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Create Environment Variables

Create a `.env` file:

```env
DB_HOST=localhost
DB_PORT=5432
DB_NAME=Market_Intelligence_Platform
DB_USER=postgres
DB_PASSWORD=your_password
```

### Run Application

```bash
python main.py
```

## Learning Outcomes

Through this project I practiced:

* PostgreSQL Database Design
* SQL CRUD Operations
* Foreign Keys and Joins
* Python Database Connectivity
* Error Handling
* Environment Variable Management
* Git and GitHub Workflow
* Backend Project Structure

## Future Improvements

* FastAPI Integration
* REST API Endpoints
* SQLAlchemy ORM
* User Authentication
* Docker Support
* Unit Testing

## Author

Vishnu Sivaprasadan

Backend Development Comeback Journey
