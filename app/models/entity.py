from pydantic import BaseModel
from typing import Optional

class EntityLinkingRequest(BaseModel):
    term: str

class EntityLinkingResponse(BaseModel):
    wikipedia_page_title: Optional[str]
    wikidata_id: Optional[str]
    confidence_score: float
    is_unrelated: bool
    description: Optional[str] 