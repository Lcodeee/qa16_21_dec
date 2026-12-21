from playwright.async_api import Page
from config.settings import settings
from tests.utils.logger import logger

class BasePage:
    """Base class for all Page Objects."""
    
    def __init__(self, page: Page):
        self.page = page
        self.timeout = settings.TIMEOUT_SECONDS * 1000  # Convert to milliseconds
    
    async def navigate_to(self, url: str = None):
        """Navigate to a specific URL or the base URL."""
        target_url = url or settings.BASE_URL
        logger.info(f"Navigating to: {target_url}")
        await self.page.goto(target_url, wait_until="networkidle", timeout=self.timeout)
    
    async def get_title(self) -> str:
        """Get the current page title."""
        title = await self.page.title()
        logger.info(f"Page title: {title}")
        return title
    
    async def get_url(self) -> str:
        """Get the current page URL."""
        url = self.page.url
        logger.info(f"Current URL: {url}")
        return url
    
    async def wait_for_element(self, selector: str, timeout: int = None):
        """Wait for an element to be visible."""
        wait_timeout = timeout or self.timeout
        logger.info(f"Waiting for element: {selector}")
        await self.page.wait_for_selector(selector, timeout=wait_timeout, state="visible")
    
    async def find_element(self, selector: str):
        """Find an element by selector."""
        logger.info(f"Finding element: {selector}")
        return self.page.locator(selector)
    
    async def click_element(self, selector: str):
        """Click an element."""
        logger.info(f"Clicking element: {selector}")
        await self.page.click(selector)
    
    async def fill_input(self, selector: str, text: str):
        """Fill an input field."""
        logger.info(f"Filling input: {selector} with text: {text}")
        await self.page.fill(selector, text)
    
    async def get_text(self, selector: str) -> str:
        """Get text from an element."""
        logger.info(f"Getting text from: {selector}")
        text = await self.page.text_content(selector)
        return text if text else ""
    
    async def is_visible(self, selector: str) -> bool:
        """Check if an element is visible."""
        try:
            is_visible = await self.page.is_visible(selector, timeout=5000)
            logger.info(f"Element {selector} visible: {is_visible}")
            return is_visible
        except Exception as e:
            logger.warning(f"Element {selector} not visible: {e}")
            return False
    
    async def take_screenshot(self, filename: str):
        """Take a screenshot of the current page."""
        import os
        from config.settings import settings
        filepath = os.path.join(settings.SCREENSHOT_DIR, filename)
        logger.info(f"Taking screenshot: {filepath}")
        await self.page.screenshot(path=filepath)
