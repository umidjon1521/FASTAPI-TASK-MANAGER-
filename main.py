from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List
from models import Task

app = FastAPI(title="Smart Task Manager API")

tasks = []


class Task(BaseModel):
    id: int
    title: str
    category: str
    priority: str
    progress: int
    completed: bool = False


@app.get("/")
def home():
    return {"message": "Welcome to Smart Task Manager API"}


@app.get("/tasks")
def get_tasks():
    return tasks


@app.post("/tasks")
def create_task(task: Task):
    tasks.append(task.dict())
    return {"message": "Task added successfully", "task": task}


@app.get("/tasks/{task_id}")
def get_task(task_id: int):
    for task in tasks:
        if task["id"] == task_id:
            return task
    raise HTTPException(status_code=404, detail="Task not found")


@app.put("/tasks/{task_id}")
def update_task(task_id: int, updated_task: Task):
    for index, task in enumerate(tasks):
        if task["id"] == task_id:
            tasks[index] = updated_task.dict()
            return {"message": "Task updated"}
    raise HTTPException(status_code=404, detail="Task not found")


@app.delete("/tasks/{task_id}")
def delete_task(task_id: int):
    for index, task in enumerate(tasks):
        if task["id"] == task_id:
            tasks.pop(index)
            return {"message": "Task deleted"}
    raise HTTPException(status_code=404, detail="Task not found")


@app.post("/tasks")
def create_task(task: Task):
    tasks.append(task.dict())
    return {"message": "Task added", "task": task}