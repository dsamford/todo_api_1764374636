from fastapi import FastAPI

app = FastAPI(title="todo_api_1764374636")


@app.get("/")
async def root():
    return {"message": "Welcome to todo_api_1764374636"}


@app.get("/health")
async def health():
    return {"status": "healthy"}
