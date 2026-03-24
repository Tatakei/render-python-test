from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def read_root():
    return {"status": "success", "message": "Deployed from GitHub to Render!"}

@app.get("/items/{item_id}")
def read_item(item_id: int):
    return {"item_id": item_id, "platform": "Render"}
