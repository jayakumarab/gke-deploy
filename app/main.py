from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message": "FastAPI running on GKE"}

@app.get("/health")
def health():
    return {"status": "healthy"}