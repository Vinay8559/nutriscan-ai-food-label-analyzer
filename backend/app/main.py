from fastapi import FastAPI

app = FastAPI(title="NutriScan AI Backend")

@app.get("/")
def root():
    return {"status": "NutriScan AI backend running"}
