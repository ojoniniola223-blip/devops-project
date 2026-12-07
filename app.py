from fastapi import FastAPI
app = FastAPI()
@app.get("/")
def root(): return {"message": "Hello from DevOps pipeline!"}
@app.get("/health")
def health(): return {"status": "healthy"}
