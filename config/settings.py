import os
from dotenv import load_dotenv

load_dotenv()

class Settings:
    # Browser Configuration
    HEADLESS_MODE = os.getenv("HEADLESS_MODE", "true").lower() == "true"
    BROWSER_TYPE = os.getenv("BROWSER_TYPE", "chromium")
    TIMEOUT_SECONDS = int(os.getenv("TIMEOUT_SECONDS", "30"))
    WAIT_TIME = int(os.getenv("WAIT_TIME", "10"))
    
    # Website Configuration
    BASE_URL = os.getenv("BASE_URL", "https://www.amazon.com")
    
    # Logging Configuration
    LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")
    LOG_DIR = os.getenv("LOG_DIR", "reports/execution-logs")
    
    # Allure Reports Configuration
    ALLURE_RESULTS_DIR = os.getenv("ALLURE_RESULTS_DIR", "reports/allure-results")
    
    # Screenshot Configuration
    SCREENSHOT_ON_FAILURE = os.getenv("SCREENSHOT_ON_FAILURE", "true").lower() == "true"
    SCREENSHOT_DIR = os.getenv("SCREENSHOT_DIR", "artifacts/screenshots")
    
    # Trace Configuration
    TRACE_ENABLED = os.getenv("TRACE_ENABLED", "true").lower() == "true"
    TRACE_DIR = os.getenv("TRACE_DIR", "artifacts/playwright-traces")
    
    # Ensure directories exist
    @staticmethod
    def ensure_directories():
        for directory in [Settings.LOG_DIR, Settings.SCREENSHOT_DIR, Settings.TRACE_DIR]:
            os.makedirs(directory, exist_ok=True)

settings = Settings()
