from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.entity_linking import router as entity_linking_router

app = FastAPI(
    title="Entity Linking API",
    description="API for performing entity linking using spaCy and Wikipedia",
    version="1.0.0"
)

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, replace with specific origins
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(entity_linking_router)

@app.get("/")
async def root():
    """
    Root endpoint with API information
    """
    return {
        "message": "Entity Linking API",
        "version": "1.0.0",
        "endpoints": {
            "POST /entity-linking": "Perform entity linking on a term",
            "GET /health": "Health check",
            "GET /docs": "API documentation"
        }
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000) 