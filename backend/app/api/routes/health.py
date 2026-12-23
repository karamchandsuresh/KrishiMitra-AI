from fastapi import APIRouter

# Create an API router
router = APIRouter()


# Homepage endpoint
@router.get("/")
def home():
    return {
        "message": "Welcome to KrishiMitra AI!",
        "project": "KrishiMitra AI",
        "status": "Backend is running successfully"
    }


# Health-check endpoint
@router.get("/health")
def health_check():
    return {
        "status": "healthy",
        "application": "KrishiMitra AI"
    }
