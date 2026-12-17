import os
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(title="Task Tracker API")

APP_ENV = os.getenv("APP_ENV", "development")

class Task(BaseModel):
    title: str
    completed: bool = False

tasks = []

@app.get("/")
def read_root():
    return {"message": "Task Tracker API is running", "environment": APP_ENV}

@app.get("/tasks")
def get_tasks():
    return tasks

@app.post("/tasks")
def create_task(task: Task):
    task_data = {"id": len(tasks) + 1, "title": task.title, "completed": task.completed}
    tasks.append(task_data)
    return task_data

@app.put("/tasks/{task_id}")
def update_task(task_id: int, task: Task):
    for t in tasks:
        if t["id"] == task_id:
            t["title"] = task.title
            t["completed"] = task.completed
            return t
    raise HTTPException(status_code=404, detail="Task not found")

@app.delete("/tasks/{task_id}")
def delete_task(task_id: int):
    for i, t in enumerate(tasks):
        if t["id"] == task_id:
            tasks.pop(i)
            return {"message": "Task deleted"}
    raise HTTPException(status_code=404, detail="Task not found")
