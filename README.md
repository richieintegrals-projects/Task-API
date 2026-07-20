# Task API

A simple to-do list REST API built with FastAPI and Python. Manages tasks in memory — no database required.

## How to run

# 1. Clone the repository
git clone [https://github.com/richieintegrals-projects/Task-API]
cd backend-server

# 2. Create and activate virtual environment
python -m venv venv
venv\Scripts\activate

# 3. Install dependencies
pip install fastapi uvicorn

# 4. Start the server
uvicorn main:app --reload
```

Server runs at http://localhost:8000

## Endpoints

| Method | Path | Description | Status Codes |
|---|---|---|---|
| GET | / | API info | 200 |
| GET | /health | Server health check | 200 |
| GET | /tasks | List all tasks | 200 |
| GET | /tasks/{id} | Get a single task | 200, 404 |
| POST | /tasks | Create a new task | 201, 400 |
| PUT | /tasks/{id} | Update a task title | 200, 400, 404 |
| DELETE | /tasks/{id} | Delete a task | 204, 404 |

## Example curl output


$ curl.exe -i http://localhost:8000/tasks/1 (curl.exe because of windows powershell)
HTTP/1.1 200 OK
content-type: application/json
{"id":1,"title":"Buy groceries","done":false}

## Swagger UI

Interactive documentation available at http://localhost:8000/docs