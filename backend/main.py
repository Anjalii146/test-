from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import os
from contextlib import asynccontextmanager

from backend.api import router
from backend.data_generator import save_transactions

@asynccontextmanager
async def lifespan(app: FastAPI):
    """Startup and shutdown events"""
    # Startup: Generate transactions data
    print("🚀 Starting MoneyMate Backend...")
    
    # Create data directory if it doesn't exist
    os.makedirs("data", exist_ok=True)
    os.makedirs("assets", exist_ok=True)
    
    # Generate transactions CSV
    save_transactions("data/transactions.csv")
    
    print("✅ Backend ready on http://localhost:8001")
    print("📊 API Docs available at http://localhost:8001/docs")
    
    yield
    
    # Shutdown
    print("👋 Shutting down MoneyMate Backend...")

# Initialize FastAPI app
app = FastAPI(
    title="MoneyMate Backend",
    description="Gen Z Financial Assistant API",
    version="1.0.0",
    lifespan=lifespan
)

# CORS middleware for frontend communication
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:8501", "http://127.0.0.1:8501"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include API router
app.include_router(router, prefix="/api", tags=["MoneyMate API"])

# Root endpoint
@app.get("/")
async def root():
    return {
        "message": "MoneyMate Backend API",
        "version": "1.0.0",
        "docs": "/docs",
        "status": "running"
    }

# Health check
@app.get("/health")
async def health_check():
    return {"status": "healthy", "service": "moneymate-backend"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("backend.main:app", host="0.0.0.0", port=8001, reload=True)
