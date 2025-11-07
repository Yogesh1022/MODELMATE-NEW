"""Minimal FastAPI test - to isolate uvicorn shutdown issue"""
from fastapi import FastAPI

app = FastAPI()

@app.get("/")
async def root():
    return {"message": "Minimal test OK"}

@app.get("/test")
async def test():
    return {"status": "working"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8001)
