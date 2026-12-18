from fastapi import FastAPI
from db import *

app = FastAPI()

@app.post("/create_collection")
async def _(name: str):
    create_collection(name)
    return "created"



@app.post("/create_user")
async def _(username: str, password: str):
    create_user(username, password)
    return "created"


@app.post("/read_user")
async def _():
    data = read_user()
    result = []
    for doc in data:
        result.append(
            {
                "_id": str(doc["_id"]),
                "username": doc["username"],
                "password": doc["password"]
            }
        )

    return result


@app.post("/update_user")
async def _(id, username, password):
    update_user(id, username, password)
    return "updated"


@app.post("/delete_user")
async def _(id):
    delete_user(id)
    return "deleted"
