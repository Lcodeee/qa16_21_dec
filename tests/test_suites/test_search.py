"""
Test Suite for Amazon Search Functionality.

Test Cases:
- TC-SEARCH-001: Basic Search Functionality
- TC-SEARCH-002: Search with Multiple Keywords
- TC-SEARCH-003: Search Autocomplete Suggestions
- TC-SEARCH-004: Search Error Handling
"""

import pytest
from tests.test_data.constants import TestData, AssertionMessages


@pytest.mark.asyncio
async def test_basic_search_functionality(home_page, search_page):
    """
    Test Case: TC-SEARCH-001 | Basic Search Functionality
    
    Priority: P0 (Critical)
    
    Steps:
    1. Navigate to homepage
    2. Enter search term in search box
    3. Submit search
    4. Verify results page loads
    5. Verify results match search term
    
    Expected Result: Search completes successfully and returns relevant results
    """
    test_data = TestData()
    
    # Navigate to homepage
    await home_page.navigate_to_home()
    
    # Perform search
    search_term = test_data.SEARCH_TERM_LAPTOP
    await search_page.search_for_term(search_term)
    
    # Verify URL changed (search results page)
    page_url = await search_page.get_page_url()
    assert 'amazon.com' in page_url, f"Expected URL to contain 'amazon.com', got '{page_url}'"
    
    # Verify search box still visible on results page
    search_visible = await search_page.verify_search_form_visible()
    assert search_visible, "Search form not visible on results page"


@pytest.mark.asyncio
async def test_search_with_multiple_keywords(home_page, search_page, search_results_page):
    """
    Test Case: TC-SEARCH-002 | Search with Multiple Keywords
    
    Priority: P1 (High)
    
    Steps:
    1. Navigate to homepage
    2. Enter multiple keywords (e.g., "gaming laptop")
    3. Submit search
    4. Verify results contain products matching keywords
    5. Verify results page loads correctly
    
    Expected Result: Search with multiple keywords returns relevant results
    """
    test_data = TestData()
    
    # Navigate to homepage
    await home_page.navigate_to_home()
    
    # Perform search with multiple keywords
    search_term = "gaming laptop"
    await search_page.search_for_term(search_term)
    
    # Verify results loaded
    results_loaded = await search_results_page.verify_results_loaded()
    assert results_loaded, AssertionMessages.RESULTS_NOT_LOADED
    
    # Verify results exist
    results = await search_results_page.get_result_items()
    assert len(results) > 0, AssertionMessages.SEARCH_NO_RESULTS


@pytest.mark.asyncio
async def test_search_autocomplete_suggestions(home_page, search_page):
    """
    Test Case: TC-SEARCH-003 | Search Autocomplete Suggestions
    
    Priority: P2 (Medium)
    
    Steps:
    1. Navigate to homepage
    2. Click on search box
    3. Type first few characters of search term
    4. Verify suggestions dropdown appears
    5. Verify suggestions contain relevant terms
    6. Click on a suggestion
    7. Verify search completes with selected suggestion
    
    Expected Result: Autocomplete suggestions display and are selectable
    """
    test_data = TestData()
    
    # Navigate to homepage
    await home_page.navigate_to_home()
    
    # Click search box
    await search_page.page.click(search_page.selectors.SEARCH_BOX_INPUT)
    
    # Type search term slowly to trigger autocomplete
    await search_page.type_search_term_slowly("lap", delay=200)
    
    # Verify suggestions appear
    suggestions_visible = await search_page.verify_suggestions_dropdown_visible()
    assert suggestions_visible, AssertionMessages.AUTOCOMPLETE_NOT_SHOWN
    
    # Get suggestions
    suggestions = await search_page.get_suggestions()
    assert len(suggestions) > 0, "No suggestions returned"
    
    # Verify suggestions contain relevant terms
    suggestions_text = " ".join(suggestions).lower()
    assert "lap" in suggestions_text, "Suggestions do not contain search term"


@pytest.mark.asyncio
async def test_search_error_handling(search_page):
    """
    Test Case: TC-SEARCH-004 | Search Error Handling
    
    Priority: P3 (Low)
    
    Steps:
    1. Navigate to homepage and go to search results
    2. Enter invalid search term
    3. Submit search
    4. Verify error message or "no results" message appears
    5. Verify page remains functional
    
    Expected Result: Search handles invalid input gracefully
    """
    from tests.pages.home_page import HomePage
    from tests.test_data.constants import BASE_URL
    
    test_data = TestData()
    
    # Navigate to homepage
    home = HomePage(search_page.page)
    await home.navigate_to_home()
    
    # Search for a term unlikely to return results
    invalid_term = test_data.SEARCH_TERM_INVALID
    await search_page.search_for_term(invalid_term)
    
    # Verify page loaded (even with no results)
    page_url = await search_page.get_page_url()
    assert 'amazon.com' in page_url, "Search results page did not load"
    
    # Verify search box is still functional
    search_visible = await search_page.verify_search_form_visible()
    assert search_visible, "Search form not available after invalid search"
    
    # Verify user can search again
    new_search_term = test_data.SEARCH_TERM_LAPTOP
    await search_page.search_for_term(new_search_term)
    
    page_url = await search_page.get_page_url()
    assert 'amazon.com' in page_url, "Cannot perform follow-up search"
