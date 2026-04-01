from fastapi import APIRouter, HTTPException

from app.models.entity import EntityLinkingRequest, EntityLinkingResponse
from app.services.entity_linking import perform_entity_linking_api

router = APIRouter()

@router.post("/entity-linking", response_model=EntityLinkingResponse)
async def entity_linking_endpoint(request: EntityLinkingRequest):
    """
    Perform entity linking on the provided term.
    
    Args:
        request: EntityLinkingRequest containing the term to link
        
    Returns:
        EntityLinkingResponse with linking results
    """
    try:
        result = perform_entity_linking_api(request.term)
        return EntityLinkingResponse(**result)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Entity linking failed: {str(e)}")

@router.get("/health")
async def health_check():
    """
    Health check endpoint to verify the API is running
    """
    return {"status": "healthy", "message": "Entity Linking API is running"} 