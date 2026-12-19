
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(title="API Sentinel Demo API")

users = [
    {"id": 1, "name": "Arun", "email": "arun@gmail.com"},
    {"id": 2, "name": "Priya", "email": "priya@gmail.com"}
]

class User(BaseModel):
    name: str
    email: str

class Login(BaseModel):
    username: str
    password: str

@app.get("/health")
def health():
    return {"status": "API is running"}

@app.get("/users")
def get_users():
    return users

@app.get("/users/{user_id}")
def get_user(user_id: int):
    for user in users:
        if user["id"] == user_id:
            return user
    raise HTTPException(status_code=404, detail="User not found")

@app.post("/users", status_code=201)
def create_user(user: User):
    new_user = {
        "id": max([u["id"] for u in users], default=0) + 1,
        "name": user.name,
        "email": user.email
    }
    users.append(new_user)
    return new_user

@app.post("/login")
def login(data: Login):
    if data.username == "admin" and data.password == "admin123":
        return {"message": "Login successful", "token": "demo-token"}
    raise HTTPException(status_code=401, detail="Invalid credentials")
