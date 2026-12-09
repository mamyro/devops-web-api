from fastapi import FastAPI

app = FastAPI()

@app.get("/devops")
def devops():
    return {"message": "Hello DevOps!"}

@app.get("/health")
def health():
    return {"status": "healthy"}

@app.get("/version")
def version():
    return {"version": "1.0.0"}

@app.get("/ready")
def ready():
    return {"status": "ready"}
