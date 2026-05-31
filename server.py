from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

users = {}

class User(BaseModel):
    username: str
    password: str

@app.post("/register")
def register(user: User):
    if user.username in users:
        return {"status": "exists"}

    users[user.username] = {
        "password": user.password,
        "videos": []
    }

    return {"status": "created"}

@app.post("/login")
def login(user: User):
    if user.username not in users:
        return {"status": "no_user"}

    if users[user.username]["password"] != user.password:
        return {"status": "wrong_password"}

    return {"status": "ok", "videos": users[user.username]["videos"]}

@app.post("/add_video")
def add_video(username: str, title: str, path: str):
    users[username]["videos"].append({
        "title": title,
        "file": path
    })
    return {"status": "added"}

@app.get("/videos/{username}")
def get_videos(username: str):
    return users.get(username, {}).get("videos", [])
