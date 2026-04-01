# --- Original FastAPI implementation (moved to app/ directory structure) ---
# 
# def perform_entity_linking(term: str) -> dict:
#     """
#     Performs Entity Linking to resolve the input term to a precise Wikipedia page.
#     This step is crucial for disambiguation.
# 
#     Args:
#         term (str): The input term (e.g., "David Hume", "ontology").
# 
#     Returns:
#         dict: A dictionary containing:
#             - 'wikipedia_page_title' (str): The precise Wikipedia page title (e.g., "David Hume (philosopher)").
#             - 'wikidata_id' (str): The corresponding Wikidata ID.
#             - 'confidence_score' (float): A score indicating the confidence of the link.
#             - 'is_unrelated' (bool): True if no confident link could be established.
#     """
#     print(f"Performing Entity Linking for: {term}")
#     # Placeholder for an actual Entity Linking tool/service (e.g., spaCy, REL, DBpedia Spotlight API)
#     # In a real system, this would involve API calls or a local EL model.
# 
#     # Example mock logic for common terms
#     if term.lower() == "david hume":
#         return {
#             'wikipedia_page_title': "David Hume", # Wikipedia often redirects to primary article
#             'wikidata_id': "Q37163", # Wikidata ID for David Hume
#             'confidence_score': 0.98,
#             'is_unrelated': False
#         }
#     elif term.lower() == "ontology":
#         return {
#             'wikipedia_page_title': "Ontology", # General ontology page
#             'wikidata_id': "Q12558", # Wikidata ID for Ontology
#             'confidence_score': 0.95,
#             'is_unrelated': False
#         }
#     elif term.lower() == "positron":
#         return {
#             'wikipedia_page_title': "Positron",
#             'wikidata_id': "Q103628",
#             'confidence_score': 0.97,
#             'is_unrelated': False
#         }
#     else:
#         # Fallback for terms not confidently linked
#         print(f"Could not confidently link '{term}'. Marking as potentially unrelated.")
#         return {
#             'wikipedia_page_title': None,
#             'wikidata_id': None,
#             'confidence_score': 0.1,
#             'is_unrelated': True
#         }
# 
# # --- FastAPI Application ---
# 
# from fastapi import FastAPI, HTTPException
# from pydantic import BaseModel
# import spacy
# from spacy_entity_linker import EntityLinker
# import requests
# from typing import Optional
# import json
# 
# # Initialize FastAPI app
# app = FastAPI(
#     title="Entity Linking API",
#     description="API for performing entity linking using spaCy and Wikipedia",
#     version="1.0.0"
# )
# 
# # Load spaCy model and entity linker
# try:
#     nlp = spacy.load("en_core_web_sm")
#     # Add entity linker to the pipeline
#     entity_linker = EntityLinker()
#     nlp.add_pipe("entity_linker", last=True)
#     print("spaCy model and entity linker loaded successfully")
# except Exception as e:
#     print(f"Error loading spaCy model: {e}")
#     print("Please install the required models:")
#     print("python -m spacy download en_core_web_sm")
#     print("pip install spacy-entity-linker")
# 
# # Pydantic model for request
# class EntityLinkingRequest(BaseModel):
#     term: str
# 
# # Pydantic model for response
# class EntityLinkingResponse(BaseModel):
#     wikipedia_page_title: Optional[str]
#     wikidata_id: Optional[str]
#     confidence_score: float
#     is_unrelated: bool
# 
# def get_wikipedia_info(wikipedia_id: str) -> dict:
#     """
#     Get Wikipedia page title and Wikidata ID from Wikipedia API
#     """
#     try:
#         # Get page info from Wikipedia API
#         wiki_url = f"https://en.wikipedia.org/api/rest_v1/page/summary/{wikipedia_id}"
#         response = requests.get(wiki_url, timeout=10)
#         
#         if response.status_code == 200:
#             data = response.json()
#             return {
#                 'wikipedia_page_title': data.get('title'),
#                 'wikidata_id': data.get('wikibase_item'),
#                 'confidence_score': 0.9,  # High confidence for successful API call
#                 'is_unrelated': False
#             }
#         else:
#             return {
#                 'wikipedia_page_title': None,
#                 'wikidata_id': None,
#                 'confidence_score': 0.1,
#                 'is_unrelated': True
#             }
#     except Exception as e:
#         print(f"Error fetching Wikipedia info: {e}")
#         return {
#             'wikipedia_page_title': None,
#             'wikidata_id': None,
#             'confidence_score': 0.1,
#             'is_unrelated': True
#         }
# 
# def perform_entity_linking_api(term: str) -> dict:
#     """
#     Performs Entity Linking using spaCy and spaCy-entity-linker to resolve the input term to a precise Wikipedia page.
#     This step is crucial for disambiguation.
# 
#     Args:
#         term (str): The input term (e.g., "David Hume", "ontology").
# 
#     Returns:
#         dict: A dictionary containing:
#             - 'wikipedia_page_title' (str): The precise Wikipedia page title (e.g., "David Hume (philosopher)").
#             - 'wikidata_id' (str): The corresponding Wikidata ID.
#             - 'confidence_score' (float): A score indicating the confidence of the link.
#             - 'is_unrelated' (bool): True if no confident link could be established.
#     """
#     print(f"Performing Entity Linking for: {term}")
#     
#     try:
#         # Process the term with spaCy
#         doc = nlp(term)
#         
#         # Check if any entities were found
#         if doc.ents:
#             # Get the first entity (most relevant)
#             entity = doc.ents[0]
#             
#             # Get entity linking information
#             if hasattr(entity, '_.kb_ents'):
#                 kb_ents = entity._.kb_ents
#                 
#                 if kb_ents:
#                     # Get the first (most confident) entity link
#                     kb_ent = kb_ents[0]
#                     wikipedia_id = kb_ent[0]
#                     confidence = kb_ent[1]
#                     
#                     # Get detailed information from Wikipedia API
#                     wiki_info = get_wikipedia_info(wikipedia_id)
#                     
#                     if not wiki_info['is_unrelated']:
#                         return {
#                             'wikipedia_page_title': wiki_info['wikipedia_page_title'],
#                             'wikidata_id': wiki_info['wikidata_id'],
#                             'confidence_score': confidence,
#                             'is_unrelated': False
#                         }
#         
#         # Fallback: try to find exact matches in the entity linker's knowledge base
#         if hasattr(entity_linker, 'kb'):
#             # Search for the term in the knowledge base
#             candidates = entity_linker.kb.get_candidates(term)
#             
#             if candidates:
#                 # Get the most confident candidate
#                 best_candidate = max(candidates, key=lambda x: x.prior_prob)
#                 
#                 if best_candidate.prior_prob > 0.1:  # Confidence threshold
#                     wiki_info = get_wikipedia_info(best_candidate.entity_)
#                     
#                     if not wiki_info['is_unrelated']:
#                         return {
#                             'wikipedia_page_title': wiki_info['wikipedia_page_title'],
#                             'wikidata_id': wiki_info['wikidata_id'],
#                             'confidence_score': best_candidate.prior_prob,
#                             'is_unrelated': False
#                         }
#         
#         # If no confident link found, return unrelated
#         print(f"Could not confidently link '{term}'. Marking as potentially unrelated.")
#         return {
#             'wikipedia_page_title': None,
#             'wikidata_id': None,
#             'confidence_score': 0.1,
#             'is_unrelated': True
#         }
#         
#     except Exception as e:
#         print(f"Error in entity linking: {e}")
#         return {
#             'wikipedia_page_title': None,
#             'wikidata_id': None,
#             'confidence_score': 0.1,
#             'is_unrelated': True
#         }
# 
# @app.post("/entity-linking", response_model=EntityLinkingResponse)
# async def entity_linking_endpoint(request: EntityLinkingRequest):
#     """
#     Perform entity linking on the provided term.
#     
#     Args:
#         request: EntityLinkingRequest containing the term to link
#         
#     Returns:
#         EntityLinkingResponse with linking results
#     """
#     try:
#         result = perform_entity_linking_api(request.term)
#         return EntityLinkingResponse(**result)
#     except Exception as e:
#         raise HTTPException(status_code=500, detail=f"Entity linking failed: {str(e)}")
# 
# @app.get("/health")
# async def health_check():
#     """
#     Health check endpoint to verify the API is running
#     """
#     return {"status": "healthy", "message": "Entity Linking API is running"}
# 
# @app.get("/")
# async def root():
#     """
#     Root endpoint with API information
#     """
#     return {
#         "message": "Entity Linking API",
#         "version": "1.0.0",
#         "endpoints": {
#             "POST /entity-linking": "Perform entity linking on a term",
#             "GET /health": "Health check",
#             "GET /docs": "API documentation"
#         }
#     }
# 
# if __name__ == "__main__":
#     import uvicorn
#     uvicorn.run(app, host="0.0.0.0", port=8000)