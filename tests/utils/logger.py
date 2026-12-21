import logging
import os
from config.settings import settings

# Ensure log directory exists
os.makedirs(settings.LOG_DIR, exist_ok=True)

# Create logger
logger = logging.getLogger("qa_automation")
logger.setLevel(settings.LOG_LEVEL)

# Create file handler
log_file = os.path.join(settings.LOG_DIR, "qa_automation.log")
file_handler = logging.FileHandler(log_file)
file_handler.setLevel(settings.LOG_LEVEL)

# Create console handler
console_handler = logging.StreamHandler()
console_handler.setLevel(settings.LOG_LEVEL)

# Create formatter
formatter = logging.Formatter(
    "%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S"
)
file_handler.setFormatter(formatter)
console_handler.setFormatter(formatter)

# Add handlers to logger
if not logger.handlers:
    logger.addHandler(file_handler)
    logger.addHandler(console_handler)
