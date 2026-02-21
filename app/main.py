from fastapi import FastAPI

app = FastAPI(title="AI Backend Engineering")

@app.get("/health")
def health():
    return {"status": "ok", "message": "AI backend running"}