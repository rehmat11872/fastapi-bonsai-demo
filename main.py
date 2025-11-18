from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class UserCreate(BaseModel):
    name: str

# Mock data
users = [
    {"id": 1, "name": "Alice"},
    {"id": 2, "name": "Bob"},
]

@app.get("/users")
def get_users():
    return users

@app.get("/users/{user_id}")
def get_user(user_id: int):
    for user in users:
        if user["id"] == user_id:
            return user
    return {"error": "User not found"}

@app.post("/add_user")
def add_user(user: UserCreate):
    new_id = max((u["id"] for u in users), default=0) + 1
    new_user = {"id": new_id, "name": user.name}
    users.append(new_user)
    return new_user
