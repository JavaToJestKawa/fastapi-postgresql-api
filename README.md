# FastAPI PostgreSQL API

Work-in-progress REST API project built with FastAPI, PostgreSQL, SQLAlchemy and Pydantic.

## Description

FastAPI PostgreSQL API is a backend project created while learning modern API development with Python and FastAPI.

The project is currently in progress and is being developed step by step as part of a course-based learning path. At this stage, the application includes basic API structure, database integration, SQLAlchemy models, Pydantic schemas, user creation, password hashing and JWT-based authentication.

The main goal of the project is to understand how real backend applications are structured, how REST API endpoints work, how to connect FastAPI with a PostgreSQL database, and how authentication is implemented using access tokens.

## Current Features

* FastAPI application structure
* PostgreSQL database connection
* SQLAlchemy ORM models
* Pydantic request and response schemas
* CRUD operations for posts
* Create user endpoint
* Password hashing with Passlib and bcrypt
* Login endpoint
* JWT access token generation
* OAuth2 password flow basics
* Dependency-based database sessions
* Error handling with HTTP exceptions
* Interactive API documentation with Swagger UI

## Technologies

* Python
* FastAPI
* PostgreSQL
* SQLAlchemy
* Pydantic
* Uvicorn
* Psycopg 3
* Passlib
* bcrypt
* python-jose
* JWT
* OAuth2

## Project Structure

```text
app/
├── main.py
├── models.py
├── schemas.py
├── database.py
├── utils.py
├── oauth2.py
└── routers/
    ├── post.py
    ├── user.py
    └── auth.py
```

## Database

The project uses PostgreSQL as the database.

Because the project uses Psycopg 3, the SQLAlchemy connection string should use:

```text
postgresql+psycopg://user:password@localhost/dbname
```

instead of:

```text
postgresql://user:password@localhost/dbname
```

## How to Run

Create and activate a virtual environment:

```bash
python -m venv venv
```

On Windows PowerShell:

```bash
venv\Scripts\Activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
uvicorn app.main:app --reload
```

Open the API documentation:

```text
http://127.0.0.1:8000/docs
```

## Environment Variables

The project should use environment variables for sensitive configuration such as database credentials and JWT secret key.

Example:

```text
DATABASE_URL=postgresql+psycopg://user:password@localhost/dbname
SECRET_KEY=your_secret_key
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
```

The `.env` file should not be committed to GitHub.

## Status

This project is still in development.

Planned or upcoming improvements may include:

* Better project structure with routers
* Full post CRUD implementation
* Authentication-protected endpoints
* Alembic database migrations
* Vote/like system
* Improved response schemas
* Automated tests
* Deployment configuration

## Learning Goals

This project helps practice:

* Building REST APIs with FastAPI
* Working with PostgreSQL
* Using SQLAlchemy ORM
* Validating data with Pydantic
* Hashing passwords securely
* Creating and verifying JWT tokens
* Using dependency injection in FastAPI
* Structuring a backend project
* Handling authentication and authorization
