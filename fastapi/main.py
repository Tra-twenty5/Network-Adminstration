from fastapi import FastAPI
app = FastAPI()
@app.get("/")
async def root():
    return {"message": "Neth Sopheaktra"}
@app.post("/")
async def create_item(name : str, age : int):
    return {"name": name, "age": age}
