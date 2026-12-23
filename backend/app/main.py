from fastapi import FastAPI
from app.api.routes import health


# Create FastAPI application
app = FastAPI(
    title="KrishiMitra AI",
    description="Bilingual AI-Based Agricultural Assistant",
    version="1.0.0"
)


# Register API routes
app.include_router(health.router)
