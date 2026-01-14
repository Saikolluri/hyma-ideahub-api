from fastapi import FastAPI

app = FastAPI(title="Hyma Ideahub API")

@app.get("/")
def root():
    return {"message": "Hyma Ideahub API is running"}

@app.post("/ideas")
def submit_idea(idea: dict):
    return {
        "status": "received",
        "idea": idea
    }

