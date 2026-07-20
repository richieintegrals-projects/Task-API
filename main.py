from fastapi import FastAPI
from fastapi.responses import JSONResponse
from pydantic import BaseModel

class TaskInput(BaseModel):
    title: str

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


# Stage 3 — Create: POST a new task 

@app.post("/tasks", status_code=201)
def create_task(body: dict):
    title = body.get("title", "").strip()
    if not title:
        return JSONResponse(status_code=400, content={"error": "title is required and cannot be empty"})
    
    new_task = {"id": next_task_id(), "title": title, "done": False}
    tasks.append(new_task)
    return new_task

# Stage 4: 
@app.put("/tasks/{id}")
def update_task(id: int, body: TaskInput):
    title = body.title.strip()
    if not title:
        return JSONResponse(status_code=400, content={"error": "title is required and cannot be empty"})
    
    for task in tasks:
        if task["id"] == id:
            task["title"] = title
            return task
    return JSONResponse(status_code=404, content={"error": f"Task {id} not found"})


@app.delete("/tasks/{id}", status_code=204)
def delete_task(id: int):
    for i, task in enumerate(tasks):
        if task["id"] == id:
            tasks.pop(i)
            return
    return JSONResponse(status_code=404, content={"error": f"Task {id} not found"})