from fastapi import FastAPI

app = FastAPI(title="PDF Tools API")

@app.get("/")
def home():
    return {"status": "PDF Tools API running"}
