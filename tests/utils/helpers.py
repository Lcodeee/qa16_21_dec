import json
from pathlib import Path
from tests.utils.logger import logger

class TestDataLoader:
    """Utility class to load and manage test data from JSON files."""
    
    @staticmethod
    def load_test_data(filename: str = "test_data.json") -> dict:
        """Load test data from a JSON file."""
        filepath = Path(__file__).parent.parent / "test_data" / filename
        try:
            with open(filepath, 'r') as f:
                data = json.load(f)
            logger.info(f"Test data loaded from: {filepath}")
            return data
        except FileNotFoundError:
            logger.error(f"Test data file not found: {filepath}")
            return {}
        except json.JSONDecodeError as e:
            logger.error(f"Error decoding JSON from {filepath}: {e}")
            return {}
    
    @staticmethod
    def get_test_data_value(key: str, filename: str = "test_data.json"):
        """Get a specific value from test data."""
        data = TestDataLoader.load_test_data(filename)
        value = data.get(key)
        if value is None:
            logger.warning(f"Key '{key}' not found in test data")
        return value

class BrowserHelper:
    """Browser-related helper methods."""
    
    @staticmethod
    async def wait_for_navigation(page, timeout: int = 30000):
        """Wait for page navigation to complete."""
        await page.wait_for_load_state("networkidle", timeout=timeout)
    
    @staticmethod
    async def close_all_dialogs(page):
        """Close any open dialogs."""
        page.once("dialog", lambda dialog: dialog.dismiss())
