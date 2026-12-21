"""
SearchPage Page Object Model.
Represents the Amazon search functionality and search input.
"""

from playwright.async_api import Page
from tests.pages.base_page import BasePage
from tests.test_data.constants import SearchPageSelectors, TestData, AssertionMessages, TIMEOUT_SHORT
from tests.utils.logger import logger


class SearchPage(BasePage):
    """Page Object for Amazon search functionality."""
    
    def __init__(self, page: Page):
        super().__init__(page)
        self.selectors = SearchPageSelectors()
        self.test_data = TestData()
    
    async def enter_search_term(self, search_term: str):
        """Enter a search term in the search box."""
        logger.info(f"Entering search term: '{search_term}'")
        await self.fill_input(self.selectors.SEARCH_INPUT, search_term)
    
    async def clear_search_input(self):
        """Clear the search input field."""
        logger.info("Clearing search input")
        await self.page.fill(self.selectors.SEARCH_INPUT, "")
    
    async def submit_search(self):
        """Submit the search by clicking the search button."""
        logger.info("Submitting search")
        await self.click_element(self.selectors.SEARCH_BUTTON)
        await self.page.wait_for_load_state("networkidle", timeout=self.timeout)
        logger.info("Search submitted and page loaded")
    
    async def search_for_term(self, search_term: str):
        """Complete search flow: enter term and submit."""
        logger.info(f"Searching for: '{search_term}'")
        await self.enter_search_term(search_term)
        await self.submit_search()
    
    async def verify_search_input_focused(self) -> bool:
        """Verify that the search input is focused."""
        try:
            is_focused = await self.page.evaluate(
                f"document.activeElement === document.querySelector('{self.selectors.SEARCH_INPUT}')"
            )
            logger.info(f"Search input focused: {is_focused}")
            return is_focused
        except Exception as e:
            logger.error(f"Error checking search input focus: {e}")
            return False
    
    async def get_search_input_value(self) -> str:
        """Get the current value in the search input."""
        try:
            value = await self.page.input_value(self.selectors.SEARCH_INPUT)
            logger.info(f"Search input value: '{value}'")
            return value
        except Exception as e:
            logger.error(f"Error getting search input value: {e}")
            return ""
    
    async def verify_suggestions_dropdown_visible(self, timeout: int = TIMEOUT_SHORT) -> bool:
        """Verify that the suggestions dropdown is visible."""
        try:
            await self.wait_for_element(self.selectors.SUGGESTIONS_DROPDOWN, timeout=timeout)
            logger.info("Suggestions dropdown is visible")
            return True
        except Exception as e:
            logger.warning(f"Suggestions dropdown not visible: {e}")
            return False
    
    async def get_suggestions(self) -> list:
        """Get list of autocomplete suggestions."""
        try:
            suggestion_elements = await self.page.locator(self.selectors.SUGGESTION_ITEMS).all()
            suggestions = []
            for element in suggestion_elements:
                text = await element.text_content()
                if text:
                    suggestions.append(text.strip())
            logger.info(f"Found {len(suggestions)} suggestions")
            return suggestions
        except Exception as e:
            logger.error(f"Error getting suggestions: {e}")
            return []
    
    async def click_first_suggestion(self):
        """Click on the first suggestion in the dropdown."""
        logger.info("Clicking first suggestion")
        await self.click_element(self.selectors.FIRST_SUGGESTION)
        await self.page.wait_for_load_state("networkidle", timeout=self.timeout)
    
    async def select_suggestion_by_text(self, text: str):
        """Select a suggestion by its text content."""
        logger.info(f"Selecting suggestion: '{text}'")
        suggestions = await self.page.locator(self.selectors.SUGGESTION_ITEMS).all()
        for suggestion in suggestions:
            suggestion_text = await suggestion.text_content()
            if suggestion_text and text in suggestion_text:
                await suggestion.click()
                await self.page.wait_for_load_state("networkidle", timeout=self.timeout)
                logger.info(f"Selected suggestion: '{text}'")
                return True
        logger.warning(f"Suggestion with text '{text}' not found")
        return False
    
    async def verify_search_button_visible(self) -> bool:
        """Verify that the search button is visible."""
        try:
            is_visible = await self.is_visible(self.selectors.SEARCH_BUTTON)
            logger.info(f"Search button visibility: {is_visible}")
            return is_visible
        except Exception as e:
            logger.error(f"Error checking search button visibility: {e}")
            return False
    
    async def verify_search_form_visible(self) -> bool:
        """Verify that the search form is visible."""
        try:
            is_visible = await self.is_visible(self.selectors.SEARCH_FORM)
            logger.info(f"Search form visibility: {is_visible}")
            return is_visible
        except Exception as e:
            logger.error(f"Error checking search form visibility: {e}")
            return False
    
    async def press_enter(self):
        """Press Enter key to submit search."""
        logger.info("Pressing Enter to submit search")
        await self.page.press(self.selectors.SEARCH_INPUT, "Enter")
        await self.page.wait_for_load_state("networkidle", timeout=self.timeout)
    
    async def search_with_enter(self, search_term: str):
        """Enter search term and press Enter to submit."""
        logger.info(f"Searching for '{search_term}' using Enter key")
        await self.enter_search_term(search_term)
        await self.press_enter()
    
    async def type_search_term_slowly(self, search_term: str, delay: int = 100):
        """Type search term slowly (useful for testing autocomplete)."""
        logger.info(f"Typing search term slowly: '{search_term}'")
        await self.page.type(self.selectors.SEARCH_INPUT, search_term, delay=delay)
    
    async def verify_multiple_suggestions_available(self, min_count: int = 1) -> bool:
        """Verify that multiple suggestions are available."""
        suggestions = await self.get_suggestions()
        has_multiple = len(suggestions) >= min_count
        logger.info(f"Multiple suggestions available: {has_multiple} (found: {len(suggestions)})")
        return has_multiple
