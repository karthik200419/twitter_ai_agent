import logging
import os

# Create logs directory if it doesn't exist
os.makedirs("logs", exist_ok=True)

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
    handlers=[
        logging.FileHandler("logs/twitter_ai_agent.log"),
        logging.StreamHandler()
    ]
)

def get_logger(name):
    """
    Returns a logger instance for the given module.
    """
    return logging.getLogger(name)