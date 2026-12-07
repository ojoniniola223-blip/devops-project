from fastapi import FastAPI
app = FastAPI()
@app.get("/")
def root(): return {"message": "Version 2 deployed automatically via GitHub Actions!"}
@app.get("/health")
def health(): return {"status": "healthy"}
