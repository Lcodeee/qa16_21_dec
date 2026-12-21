"""
SearchResultsPage Page Object Model.
Represents the Amazon search results page with filtering, sorting, and pagination.
"""

from playwright.async_api import Page
from tests.pages.base_page import BasePage
from tests.test_data.constants import SearchResultsPageSelectors, TestData, AssertionMessages, TIMEOUT_MEDIUM, TIMEOUT_LONG
from tests.utils.logger import logger


class SearchResultsPage(BasePage):
    """Page Object for Amazon search results page."""
    
    def __init__(self, page: Page):
        super().__init__(page)
        self.selectors = SearchResultsPageSelectors()
        self.test_data = TestData()
    
    async def verify_results_loaded(self, timeout: int = TIMEOUT_LONG) -> bool:
        """Verify that search results have loaded."""
        try:
            await self.wait_for_element(self.selectors.RESULTS_CONTAINER, timeout=timeout)
            logger.info("Search results loaded successfully")
            return True
        except Exception as e:
            logger.warning(f"Search results did not load: {e}")
            return False
    
    async def get_result_items(self) -> list:
        """Get all search result items."""
        try:
            result_elements = await self.page.locator(self.selectors.RESULT_ITEMS).all()
            logger.info(f"Found {len(result_elements)} search result items")
            return result_elements
        except Exception as e:
            logger.error(f"Error getting result items: {e}")
            return []
    
    async def get_result_count_displayed(self) -> str:
        """Get the displayed result count text."""
        try:
            count_text = await self.get_text(self.selectors.RESULT_COUNT)
            logger.info(f"Result count text: '{count_text}'")
            return count_text
        except Exception as e:
            logger.warning(f"Could not get result count: {e}")
            return ""
    
    async def verify_results_match_search_term(self, search_term: str, sample_size: int = 5) -> bool:
        """
        Verify that at least some results match the search term.
        Checks first N results (sample_size) for search term in title.
        """
        logger.info(f"Verifying results match search term: '{search_term}'")
        try:
            results = await self.get_result_items()
            if not results:
                logger.warning("No results found to verify")
                return False
            
            matches = 0
            search_term_lower = search_term.lower()
            
            for i, result in enumerate(results[:sample_size]):
                try:
                    title = await result.locator(self.selectors.RESULT_TITLE).text_content()
                    if title and search_term_lower in title.lower():
                        matches += 1
                        logger.info(f"Result {i+1} matches search term: '{title[:50]}...'")
                except Exception as e:
                    logger.debug(f"Could not get title from result {i+1}: {e}")
                    continue
            
            match_percentage = (matches / min(sample_size, len(results))) * 100
            logger.info(f"Match percentage: {match_percentage}%")
            return matches > 0
        except Exception as e:
            logger.error(f"Error verifying results match search term: {e}")
            return False
    
    async def get_first_result_title(self) -> str:
        """Get the title of the first search result."""
        try:
            first_result = await self.page.locator(self.selectors.FIRST_RESULT).first
            title = await first_result.locator(self.selectors.RESULT_TITLE).text_content()
            logger.info(f"First result title: '{title}'")
            return title if title else ""
        except Exception as e:
            logger.error(f"Error getting first result title: {e}")
            return ""
    
    async def get_first_result_price(self) -> str:
        """Get the price of the first search result."""
        try:
            first_result = await self.page.locator(self.selectors.FIRST_RESULT).first
            price = await first_result.locator(self.selectors.RESULT_PRICE).text_content()
            logger.info(f"First result price: '{price}'")
            return price if price else ""
        except Exception as e:
            logger.error(f"Error getting first result price: {e}")
            return ""
    
    async def click_first_result(self):
        """Click on the first search result."""
        logger.info("Clicking first search result")
        await self.click_element(self.selectors.FIRST_RESULT)
        await self.page.wait_for_load_state("networkidle", timeout=self.timeout)
    
    async def click_result_by_index(self, index: int):
        """Click on a search result by index (0-based)."""
        logger.info(f"Clicking result at index {index}")
        results = await self.get_result_items()
        if index < len(results):
            await results[index].click()
            await self.page.wait_for_load_state("networkidle", timeout=self.timeout)
        else:
            logger.warning(f"Result index {index} out of range (total: {len(results)})")
    
    async def apply_price_filter(self, min_price: str, max_price: str):
        """Apply price range filter."""
        logger.info(f"Applying price filter: ${min_price} - ${max_price}")
        # Note: Price filter implementation depends on Amazon's specific filter structure
        # This is a placeholder for the actual implementation
        logger.warning("Price filter implementation needs selector validation")
    
    async def apply_rating_filter(self, min_rating: str):
        """Apply minimum rating filter."""
        logger.info(f"Applying rating filter: {min_rating}")
        try:
            await self.click_element(self.selectors.RATING_FILTER)
            logger.info(f"Rating filter applied: {min_rating}")
        except Exception as e:
            logger.warning(f"Could not apply rating filter: {e}")
    
    async def apply_brand_filter(self, brand_name: str):
        """Apply brand filter."""
        logger.info(f"Applying brand filter: {brand_name}")
        try:
            # Find and click the brand checkbox
            brand_selector = f"text={brand_name}"
            await self.page.click(brand_selector)
            await self.page.wait_for_load_state("networkidle", timeout=TIMEOUT_MEDIUM)
            logger.info(f"Brand filter applied: {brand_name}")
        except Exception as e:
            logger.warning(f"Could not apply brand filter: {e}")
    
    async def select_sort_option(self, sort_value: str):
        """Select a sort option from the dropdown."""
        logger.info(f"Selecting sort option: {sort_value}")
        try:
            await self.page.select_option(self.selectors.SORT_DROPDOWN, sort_value)
            await self.page.wait_for_load_state("networkidle", timeout=TIMEOUT_MEDIUM)
            logger.info(f"Sort applied: {sort_value}")
        except Exception as e:
            logger.warning(f"Could not apply sort: {e}")
    
    async def get_current_sort_option(self) -> str:
        """Get the currently selected sort option."""
        try:
            selected_value = await self.page.input_value(self.selectors.SORT_DROPDOWN)
            logger.info(f"Current sort option: {selected_value}")
            return selected_value
        except Exception as e:
            logger.error(f"Error getting current sort option: {e}")
            return ""
    
    async def verify_next_page_button_visible(self) -> bool:
        """Verify that the next page button is visible."""
        try:
            is_visible = await self.is_visible(self.selectors.NEXT_PAGE_BUTTON)
            logger.info(f"Next page button visible: {is_visible}")
            return is_visible
        except Exception as e:
            logger.warning(f"Could not check next page button: {e}")
            return False
    
    async def click_next_page(self):
        """Click the next page button."""
        logger.info("Clicking next page button")
        await self.click_element(self.selectors.NEXT_PAGE_BUTTON)
        await self.page.wait_for_load_state("networkidle", timeout=TIMEOUT_MEDIUM)
        logger.info("Navigated to next page")
    
    async def verify_previous_page_button_visible(self) -> bool:
        """Verify that the previous page button is visible."""
        try:
            is_visible = await self.is_visible(self.selectors.PREVIOUS_PAGE_BUTTON)
            logger.info(f"Previous page button visible: {is_visible}")
            return is_visible
        except Exception as e:
            logger.warning(f"Could not check previous page button: {e}")
            return False
    
    async def click_previous_page(self):
        """Click the previous page button."""
        logger.info("Clicking previous page button")
        await self.click_element(self.selectors.PREVIOUS_PAGE_BUTTON)
        await self.page.wait_for_load_state("networkidle", timeout=TIMEOUT_MEDIUM)
        logger.info("Navigated to previous page")
    
    async def goto_page_number(self, page_number: int):
        """Navigate to a specific page number."""
        logger.info(f"Navigating to page {page_number}")
        # Implementation depends on pagination structure
        pass
    
    async def verify_no_results_message(self) -> bool:
        """Check if 'no results found' message is displayed."""
        try:
            is_visible = await self.is_visible(self.selectors.NO_RESULTS_MESSAGE)
            message_text = await self.get_text(self.selectors.NO_RESULTS_MESSAGE)
            logger.info(f"No results message visible: {is_visible}")
            logger.info(f"Message text: '{message_text}'")
            return is_visible and "did not match" in message_text.lower()
        except Exception as e:
            logger.debug(f"No results message check: {e}")
            return False
    
    async def get_all_result_titles(self, limit: int = None) -> list:
        """Get titles of all displayed results."""
        try:
            results = await self.get_result_items()
            titles = []
            for i, result in enumerate(results):
                if limit and i >= limit:
                    break
                try:
                    title = await result.locator(self.selectors.RESULT_TITLE).text_content()
                    if title:
                        titles.append(title.strip())
                except Exception as e:
                    logger.debug(f"Could not get title from result {i}: {e}")
                    continue
            logger.info(f"Retrieved {len(titles)} result titles")
            return titles
        except Exception as e:
            logger.error(f"Error getting all result titles: {e}")
            return []
    
    async def get_current_page_number(self) -> int:
        """Get the current page number from pagination."""
        try:
            page_numbers = await self.page.locator(self.selectors.PAGE_NUMBERS).all()
            for i, page_link in enumerate(page_numbers):
                is_active = await page_link.locator("..").evaluate("el => el.classList.contains('a-active')")
                if is_active:
                    page_text = await page_link.text_content()
                    logger.info(f"Current page: {page_text}")
                    return int(page_text)
            logger.info("Could not determine current page (possibly on page 1)")
            return 1
        except Exception as e:
            logger.error(f"Error getting current page number: {e}")
            return 1
