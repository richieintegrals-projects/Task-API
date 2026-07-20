from fastapi import FastAPI
from fastapi.responses import JSONResponse

app = FastAPI(title="Task API", description="A simple to-do list API", version= "1.0")

# Database (In-memory storage for tasks)
tasks = [
    {"id": 1, "title": "Buy groceries", "done":False},
    {"id": 2, "title": "Read FastAPI docs and watch videos", "done": True},
    {"id": 3, "title": "Build a CRUD API with FastAPI", "done": False},
]

def next_task_id():
    return max(task["id"] for task in tasks) + 1 if tasks else 1

@app.get("/")
def root():
    return{"name": "Task API", "version": "1.0", "endpoints": ["/tasks"]}

@app.get("/health")
def health():
    return{"status": "ok"}

@app.get("/tasks")
def get_tasks():
    return tasks


@app.get("/tasks/{id}")
def get_task(id: int):
    for task in tasks:
        if task["id"] == id:
            return task
    return JSONResponse(status_code=404, content={"error": f"Task{id} not found"})
