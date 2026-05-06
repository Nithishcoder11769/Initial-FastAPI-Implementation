# FastAPI Student Management API

This is a simple Student Management API built using FastAPI.

## Features

- Add students
- Get all students
- Get student by ID
- Validate student age
- Automatic Swagger documentation

## Technologies Used

- Python
- FastAPI
- Pydantic
- Uvicorn

## Installation

Clone the repository:

```bash
git clone <your-repo-url>
```

Install dependencies:

```bash
pip install fastapi uvicorn
```

Run the server:

```bash
uvicorn main:app --reload
```

## API Endpoints

### Get All Students

```http
GET /students
```

### Get Student By ID

```http
GET /students/{student_id}
```

### Add Student

```http
POST /students
```

## Interactive API Docs

Swagger UI:

```bash
http://127.0.0.1:8000/docs
```

ReDoc:

```bash
http://127.0.0.1:8000/redoc
```

## Example Request Body

```json
{
  "student_id": 1,
  "student_name": "Nithish",
  "student_education": "BTech",
  "student_age": 21
}
```