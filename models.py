from pydantic import BaseModel

class Task(BaseModel):
    id: int
    title: str       
    category: str    
    priority: str    
    progress: int    
    completed: int = 0  