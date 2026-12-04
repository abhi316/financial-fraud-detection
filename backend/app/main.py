
from fastapi import FastAPI

# Initialize FastAPI application
app = FastAPI(
    title="Financial Fraud Detection API",
    description="AI-powered financial fraud detection platform",
    version="1.0.0"
)

# Root endpoint
@app.get("/")
def home():
    return {
        "message": "Financial Fraud Detection API is running!",
        "project": "AI-Powered Financial Fraud Detection System",
        "status": "success"
    }

# Health check endpoint
@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "service": "fraud-detection-backend"
    }
