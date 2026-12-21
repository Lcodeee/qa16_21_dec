"""
HomePage Page Object Model.
Represents the Amazon homepage and its components.
"""

from playwright.async_api import Page
from tests.pages.base_page import BasePage
from tests.test_data.constants import HomePageSelectors, TestData, AssertionMessages, TIMEOUT_MEDIUM
from tests.utils.logger import logger


class HomePage(BasePage):
    """Page Object for Amazon homepage."""
    
    def __init__(self, page: Page):
        super().__init__(page)
        self.selectors = HomePageSelectors()
        self.test_data = TestData()
    
    async def navigate_to_home(self):
        """Navigate to Amazon homepage."""
        from tests.test_data.constants import BASE_URL
        await self.navigate_to(BASE_URL)
        logger.info("Navigated to Amazon homepage")
    
    async def verify_header_visible(self) -> bool:
        """Verify that the header is visible."""
        try:
            is_visible = await self.is_visible(self.selectors.HEADER)
            logger.info(f"Header visibility: {is_visible}")
            return is_visible
        except Exception as e:
            logger.error(f"Error checking header visibility: {e}")
            return False
    
    async def verify_amazon_logo_visible(self) -> bool:
        """Verify that the Amazon logo is visible."""
        try:
            is_visible = await self.is_visible(self.selectors.AMAZON_LOGO)
            logger.info(f"Amazon logo visibility: {is_visible}")
            return is_visible
        except Exception as e:
            logger.error(f"Error checking logo visibility: {e}")
            return False
    
    async def verify_search_box_visible(self) -> bool:
        """Verify that the search box is visible."""
        try:
            is_visible = await self.is_visible(self.selectors.SEARCH_BOX_INPUT)
            logger.info(f"Search box visibility: {is_visible}")
            return is_visible
        except Exception as e:
            logger.error(f"Error checking search box visibility: {e}")
            return False
    
    async def verify_search_button_visible(self) -> bool:
        """Verify that the search button is visible."""
        try:
            is_visible = await self.is_visible(self.selectors.SEARCH_SUBMIT_BUTTON)
            logger.info(f"Search button visibility: {is_visible}")
            return is_visible
        except Exception as e:
            logger.error(f"Error checking search button visibility: {e}")
            return False
    
    async def click_search_box(self):
        """Click on the search box to focus it."""
        logger.info("Clicking search box")
        await self.click_element(self.selectors.SEARCH_BOX_INPUT)
    
    async def verify_department_menu_button_visible(self) -> bool:
        """Verify that the department/All menu button is visible."""
        try:
            is_visible = await self.is_visible(self.selectors.ALL_BUTTON)
            logger.info(f"Department menu button visibility: {is_visible}")
            return is_visible
        except Exception as e:
            logger.error(f"Error checking department menu button visibility: {e}")
            return False
    
    async def click_all_button(self):
        """Click the All/Department menu button."""
        logger.info("Clicking All/Department menu button")
        await self.click_element(self.selectors.ALL_BUTTON)
    
    async def verify_department_menu_opened(self, timeout: int = TIMEOUT_MEDIUM) -> bool:
        """Verify that the department menu has opened."""
        try:
            await self.wait_for_element(self.selectors.DEPARTMENT_MENU, timeout=timeout)
            logger.info("Department menu opened successfully")
            return True
        except Exception as e:
            logger.warning(f"Department menu did not open: {e}")
            return False
    
    async def get_department_categories(self) -> list:
        """Get list of department categories from the menu."""
        try:
            category_elements = await self.page.locator(self.selectors.CATEGORY_LINKS).all()
            categories = []
            for element in category_elements:
                text = await element.text_content()
                if text:
                    categories.append(text.strip())
            logger.info(f"Found {len(categories)} department categories")
            return categories
        except Exception as e:
            logger.error(f"Error getting department categories: {e}")
            return []
    
    async def verify_promotional_sections_visible(self) -> bool:
        """Verify that promotional sections/banners are visible."""
        try:
            is_visible = await self.is_visible(self.selectors.CAROUSEL_SECTION)
            logger.info(f"Promotional sections visibility: {is_visible}")
            return is_visible
        except Exception as e:
            logger.warning(f"Could not verify promotional sections: {e}")
            return False
    
    async def verify_footer_visible(self) -> bool:
        """Verify that the footer is visible."""
        try:
            is_visible = await self.is_visible(self.selectors.FOOTER)
            logger.info(f"Footer visibility: {is_visible}")
            return is_visible
        except Exception as e:
            logger.error(f"Error checking footer visibility: {e}")
            return False
    
    async def verify_account_link_visible(self) -> bool:
        """Verify that the account link is visible."""
        try:
            is_visible = await self.is_visible(self.selectors.ACCOUNT_LINK)
            logger.info(f"Account link visibility: {is_visible}")
            return is_visible
        except Exception as e:
            logger.error(f"Error checking account link visibility: {e}")
            return False
    
    async def verify_returns_link_visible(self) -> bool:
        """Verify that the returns/orders link is visible."""
        try:
            is_visible = await self.is_visible(self.selectors.RETURNS_LINK)
            logger.info(f"Returns link visibility: {is_visible}")
            return is_visible
        except Exception as e:
            logger.error(f"Error checking returns link visibility: {e}")
            return False
    
    async def get_page_title(self) -> str:
        """Get the page title."""
        return await self.get_title()
    
    async def get_page_url(self) -> str:
        """Get the current page URL."""
        return await self.get_url()
    
    async def scroll_down(self, pixels: int = 300):
        """Scroll down the page."""
        logger.info(f"Scrolling down {pixels} pixels")
        await self.page.evaluate(f"window.scrollBy(0, {pixels})")
    
    async def scroll_to_bottom(self):
        """Scroll to the bottom of the page."""
        logger.info("Scrolling to bottom of page")
        await self.page.evaluate("window.scrollTo(0, document.body.scrollHeight)")
    
    async def scroll_to_top(self):
        """Scroll to the top of the page."""
        logger.info("Scrolling to top of page")
        await self.page.evaluate("window.scrollTo(0, 0)")
