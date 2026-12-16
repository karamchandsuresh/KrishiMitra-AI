
from fastapi import FastAPI

# Create FastAPI application
app = FastAPI(
    title="KrishiMitra AI",
    description="Bilingual AI-Based Agricultural Assistant",
    version="1.0.0"
)


@app.get("/")
def home():
    return {
        "message": "Welcome to KrishiMitra AI!",
        "project": "KrishiMitra AI",
        "status": "Backend is running successfully"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "application": "KrishiMitra AI"
    }
