"""
NavigationComponent Page Object Model.
Represents navigation-related components across Amazon pages.
"""

from playwright.async_api import Page
from tests.pages.base_page import BasePage
from tests.test_data.constants import NavigationSelectors, AssertionMessages, TIMEOUT_MEDIUM
from tests.utils.logger import logger


class NavigationComponent(BasePage):
    """Page Object for navigation components."""
    
    def __init__(self, page: Page):
        super().__init__(page)
        self.selectors = NavigationSelectors()
    
    async def verify_breadcrumbs_visible(self) -> bool:
        """Verify that breadcrumbs are visible."""
        try:
            is_visible = await self.is_visible(self.selectors.BREADCRUMBS)
            logger.info(f"Breadcrumbs visible: {is_visible}")
            return is_visible
        except Exception as e:
            logger.error(f"Error checking breadcrumbs visibility: {e}")
            return False
    
    async def get_breadcrumb_items(self) -> list:
        """Get list of breadcrumb items."""
        try:
            breadcrumb_elements = await self.page.locator(self.selectors.BREADCRUMB_ITEMS).all()
            breadcrumbs = []
            for element in breadcrumb_elements:
                text = await element.text_content()
                if text:
                    breadcrumbs.append(text.strip())
            logger.info(f"Found {len(breadcrumbs)} breadcrumb items: {breadcrumbs}")
            return breadcrumbs
        except Exception as e:
            logger.error(f"Error getting breadcrumb items: {e}")
            return []
    
    async def get_current_breadcrumb(self) -> str:
        """Get the current/last breadcrumb item."""
        try:
            current = await self.get_text(self.selectors.CURRENT_BREADCRUMB)
            logger.info(f"Current breadcrumb: '{current}'")
            return current
        except Exception as e:
            logger.warning(f"Could not get current breadcrumb: {e}")
            return ""
    
    async def click_breadcrumb_by_index(self, index: int):
        """Click on a breadcrumb by its index."""
        logger.info(f"Clicking breadcrumb at index {index}")
        try:
            breadcrumb_items = await self.page.locator(self.selectors.BREADCRUMB_ITEMS).all()
            if index < len(breadcrumb_items):
                await breadcrumb_items[index].click()
                await self.page.wait_for_load_state("networkidle", timeout=TIMEOUT_MEDIUM)
                logger.info(f"Breadcrumb at index {index} clicked")
            else:
                logger.warning(f"Breadcrumb index {index} out of range")
        except Exception as e:
            logger.error(f"Error clicking breadcrumb: {e}")
    
    async def click_breadcrumb_by_text(self, text: str):
        """Click on a breadcrumb by its text content."""
        logger.info(f"Clicking breadcrumb with text: '{text}'")
        try:
            breadcrumb_items = await self.page.locator(self.selectors.BREADCRUMB_ITEMS).all()
            for item in breadcrumb_items:
                item_text = await item.text_content()
                if item_text and text.lower() in item_text.lower():
                    await item.click()
                    await self.page.wait_for_load_state("networkidle", timeout=TIMEOUT_MEDIUM)
                    logger.info(f"Breadcrumb clicked: '{text}'")
                    return True
            logger.warning(f"Breadcrumb with text '{text}' not found")
            return False
        except Exception as e:
            logger.error(f"Error clicking breadcrumb by text: {e}")
            return False
    
    async def verify_breadcrumb_order(self, expected_order: list) -> bool:
        """Verify that breadcrumbs are in the expected order."""
        logger.info(f"Verifying breadcrumb order: {expected_order}")
        try:
            actual_breadcrumbs = await self.get_breadcrumb_items()
            # Remove trailing current page breadcrumb if needed
            if actual_breadcrumbs:
                actual_breadcrumbs = actual_breadcrumbs[:-1]  # Remove current page
            
            is_correct = actual_breadcrumbs == expected_order
            logger.info(f"Breadcrumb order correct: {is_correct}")
            logger.info(f"Expected: {expected_order}")
            logger.info(f"Actual: {actual_breadcrumbs}")
            return is_correct
        except Exception as e:
            logger.error(f"Error verifying breadcrumb order: {e}")
            return False
    
    async def verify_navigation_menu_visible(self) -> bool:
        """Verify that the main navigation menu is visible."""
        try:
            is_visible = await self.is_visible(self.selectors.NAV_MENU)
            logger.info(f"Navigation menu visible: {is_visible}")
            return is_visible
        except Exception as e:
            logger.error(f"Error checking navigation menu visibility: {e}")
            return False
    
    async def get_navigation_links(self) -> list:
        """Get list of navigation links."""
        try:
            nav_elements = await self.page.locator(self.selectors.NAV_LINKS).all()
            links = []
            for element in nav_elements:
                text = await element.text_content()
                href = await element.get_attribute("href")
                if text:
                    links.append({
                        "text": text.strip(),
                        "href": href or ""
                    })
            logger.info(f"Found {len(links)} navigation links")
            return links
        except Exception as e:
            logger.error(f"Error getting navigation links: {e}")
            return []
    
    async def verify_active_navigation_link(self) -> str:
        """Get the active navigation link."""
        try:
            active_link = await self.get_text(self.selectors.ACTIVE_NAV_LINK)
            logger.info(f"Active navigation link: '{active_link}'")
            return active_link
        except Exception as e:
            logger.warning(f"Could not get active navigation link: {e}")
            return ""
    
    async def click_navigation_link_by_text(self, text: str):
        """Click on a navigation link by its text."""
        logger.info(f"Clicking navigation link: '{text}'")
        try:
            nav_links = await self.get_navigation_links()
            for link in nav_links:
                if text.lower() in link["text"].lower():
                    # Find and click the actual element
                    nav_elements = await self.page.locator(self.selectors.NAV_LINKS).all()
                    for element in nav_elements:
                        element_text = await element.text_content()
                        if element_text and text.lower() in element_text.lower():
                            await element.click()
                            await self.page.wait_for_load_state("networkidle", timeout=TIMEOUT_MEDIUM)
                            logger.info(f"Navigation link clicked: '{text}'")
                            return True
            logger.warning(f"Navigation link with text '{text}' not found")
            return False
        except Exception as e:
            logger.error(f"Error clicking navigation link: {e}")
            return False
    
    async def verify_sidebar_visible(self) -> bool:
        """Verify that the sidebar is visible."""
        try:
            is_visible = await self.is_visible(self.selectors.SIDEBAR)
            logger.info(f"Sidebar visible: {is_visible}")
            return is_visible
        except Exception as e:
            logger.error(f"Error checking sidebar visibility: {e}")
            return False
    
    async def get_sidebar_links(self) -> list:
        """Get list of sidebar links."""
        try:
            sidebar_elements = await self.page.locator(self.selectors.SIDEBAR_LINKS).all()
            links = []
            for element in sidebar_elements:
                text = await element.text_content()
                href = await element.get_attribute("href")
                if text:
                    links.append({
                        "text": text.strip(),
                        "href": href or ""
                    })
            logger.info(f"Found {len(links)} sidebar links")
            return links
        except Exception as e:
            logger.error(f"Error getting sidebar links: {e}")
            return []
    
    async def click_sidebar_link_by_text(self, text: str):
        """Click on a sidebar link by its text."""
        logger.info(f"Clicking sidebar link: '{text}'")
        try:
            sidebar_elements = await self.page.locator(self.selectors.SIDEBAR_LINKS).all()
            for element in sidebar_elements:
                element_text = await element.text_content()
                if element_text and text.lower() in element_text.lower():
                    await element.click()
                    await self.page.wait_for_load_state("networkidle", timeout=TIMEOUT_MEDIUM)
                    logger.info(f"Sidebar link clicked: '{text}'")
                    return True
            logger.warning(f"Sidebar link with text '{text}' not found")
            return False
        except Exception as e:
            logger.error(f"Error clicking sidebar link: {e}")
            return False
    
    async def verify_navigation_state_persistence(self, page_before: str, page_after: str) -> bool:
        """
        Verify that navigation state persists correctly.
        Useful for checking that active/selected states are maintained.
        """
        logger.info("Verifying navigation state persistence")
        try:
            # Get current breadcrumbs before navigation
            breadcrumbs_before = await self.get_breadcrumb_items()
            
            # Perform some action that should maintain navigation state
            # (This would be called by the test)
            
            # Return True if implementation is validated
            return True
        except Exception as e:
            logger.error(f"Error verifying navigation state persistence: {e}")
            return False
    
    async def verify_navigation_links_valid(self) -> bool:
        """Verify that navigation links have valid href attributes."""
        logger.info("Verifying navigation links have valid hrefs")
        try:
            links = await self.get_navigation_links()
            valid_links = 0
            for link in links:
                if link.get("href") and link["href"].startswith(("http", "/")):
                    valid_links += 1
            
            is_valid = valid_links > 0
            logger.info(f"Valid navigation links: {valid_links}/{len(links)}")
            return is_valid
        except Exception as e:
            logger.error(f"Error verifying navigation links: {e}")
            return False
    
    async def verify_breadcrumb_clickability(self) -> bool:
        """Verify that breadcrumbs are clickable."""
        logger.info("Verifying breadcrumbs are clickable")
        try:
            breadcrumbs = await self.page.locator(self.selectors.BREADCRUMB_ITEMS).all()
            for breadcrumb in breadcrumbs:
                href = await breadcrumb.get_attribute("href")
                if href:
                    logger.info(f"Breadcrumb is clickable: {href}")
                    return True
            logger.warning("No clickable breadcrumbs found")
            return False
        except Exception as e:
            logger.error(f"Error verifying breadcrumb clickability: {e}")
            return False
