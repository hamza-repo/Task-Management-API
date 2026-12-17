# Task Management API

A simple REST API for creating, retrieving and deleting tasks using Python, FastAPI and PostgreSQL.

## Technologies

- Python
- FastAPI
- Uvicorn
- PostgreSQL
- SQLAlchemy
- Pydantic
- Docker and Docker Compose

## Features

- Create tasks
- Retrieve all tasks
- Retrieve a task by ID
- Delete tasks
- Input validation
- Persistent database storage
- Dockerized backend and database

## API Endpoints

- GET / - Welcome message
- GET /tasks - Get all tasks
- GET /tasks/{task_id} - Get a specific task
- POST /tasks - Create a task
- DELETE /tasks/{task_id} - Delete a task

## How to Run

1. Install Docker and Docker Compose.
2. Copy .env.example to .env.
3. Set your database credentials in .env.
4. Run the following command:

```
docker compose up --build -d
```

5. Open http://localhost:8000/docs to test the API.

## Project Files

- main.py - API endpoints
- database.py - Database connection and sessions
- models.py - SQLAlchemy models
- schemas.py - Pydantic models
- Dockerfile - Backend image configuration
- compose.yaml - Container configuration
- requirements.txt - Python dependencies

