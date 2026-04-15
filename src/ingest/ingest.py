from pathlib import Path
from src.utiles.logger import get_logger
from src.utiles.custom_exception import CustomException

KNOWLEDGE_BASE = str(Path(__file__).parent.parent.parent / "data" / "raw")



logger = get_logger(__name__)
logger.info("Starting the Bhoomi AI Ingestion Process.")

def fetch_documents():
    """ Fetches documents from the specified knowledge base directory."""
    try:
        logger.info(f"Fetching documents from {KNOWLEDGE_BASE}")
    except Exception as e:
        logger.error(f"Error fetching documents: {e}")
        raise CustomException("Failed to fetch documents.",e)




def ingest_data():
    """Runs the full ingestion pipeline and returns the vecotr store."""
    documents = fetch_documents()

if __name__=="__main__":
    ingest_data()