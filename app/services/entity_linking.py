import spacy
from spacy_entity_linker import EntityLinker
from typing import Dict, Optional, List
import logging

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# Load spaCy model and entity linker
try:
    nlp = spacy.load("en_core_web_lg")
    # Add entity linker to the pipeline
    nlp.add_pipe("entityLinker", last=True)
    logger.info("spaCy model and entity linker loaded successfully")
except Exception as e:
    logger.error(f"Error loading spaCy model: {e}")
    logger.error("Please install the required models:")
    logger.error("python -m spacy download en_core_web_lg")
    logger.error("pip install spacy-entity-linker")

def format_wikidata_id(id_value: str) -> str:
    """Format a Wikidata ID to ensure it starts with Q"""
    if isinstance(id_value, int):
        return f"Q{id_value}"
    elif isinstance(id_value, str):
        if id_value.startswith('Q'):
            return id_value
        return f"Q{id_value}"
    return str(id_value)

def get_entity_info(entity) -> Dict:
    """Get formatted entity information"""
    return {
        'wikipedia_page_title': entity.get_label(),
        'wikidata_id': format_wikidata_id(entity.get_id()),
        'confidence_score': 0.9,  # Entity linker doesn't provide confidence scores
        'is_unrelated': False,
        'description': entity.get_description()
    }

def get_best_entity_match(doc, term: str) -> Optional[Dict]:
    """
    Get the best matching entity from Wikidata for a given term.
    If term is a sentence, logs information about all detected entities.
    """
    try:
        # Process the term with spaCy
        term_doc = nlp(term)
        
        # Get linked entities
        entities = term_doc._.linkedEntities
        
        if entities:
            logger.info(f"Found {len(entities)} entities in: '{term}'")
            # Log details for each entity found
            for i, ent in enumerate(entities, 1):
                entity_info = get_entity_info(ent)
                logger.info(
                    f"Entity {i}: {ent.get_span().text}\n"
                    f"  - Label: {entity_info['wikipedia_page_title']}\n"
                    f"  - Wikidata ID: {entity_info['wikidata_id']}\n"
                    f"  - Description: {entity_info['description']}"
                )
            
            # Return the first entity if we're looking for a single match
            if len(entities) > 0:
                result = get_entity_info(entities[0])
                logger.info(f"Selected as best match: {result['wikipedia_page_title']} ({result['wikidata_id']})")
                return result
        else:
            logger.warning(f"No entities found in: '{term}'")
    
    except Exception as e:
        logger.error(f"Error in entity matching: {e}")
    
    return None

def perform_entity_linking_api(term: str) -> Dict:
    """
    Performs Entity Linking using spaCy and Wikidata to resolve the input term.
    
    Args:
        term (str): The input term (e.g., "David Hume", "ontology").
    
    Returns:
        dict: A dictionary containing:
            - 'wikipedia_page_title' (str): The precise Wikipedia page title
            - 'wikidata_id' (str): The corresponding Wikidata ID
            - 'confidence_score' (float): A score indicating the confidence of the link
            - 'is_unrelated' (bool): True if no confident link could be established
            - 'description' (str): Entity description from Wikidata
    """
    logger.info(f"Performing Entity Linking for: {term}")
    
    try:
        # Process the term with spaCy and get the best match
        entity_match = get_best_entity_match(nlp, term)
        
        if entity_match:
            return entity_match
        
        # If no confident link found, return unrelated
        logger.warning(f"Could not confidently link '{term}'. Marking as potentially unrelated.")
        return {
            'wikipedia_page_title': None,
            'wikidata_id': None,
            'confidence_score': 0.1,
            'is_unrelated': True,
            'description': None
        }
        
    except Exception as e:
        logger.error(f"Error in entity linking: {e}")
        return {
            'wikipedia_page_title': None,
            'wikidata_id': None,
            'confidence_score': 0.1,
            'is_unrelated': True,
            'description': None
        } 