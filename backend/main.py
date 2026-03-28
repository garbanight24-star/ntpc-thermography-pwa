from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def root():
    return {"message": "Backend running successfully"}

@app.get("/motors")
def get_motors():
    return ["MTR-001", "MTR-002", "MTR-003"]