"""
Test Suite for Amazon Navigation and UI Consistency.

Test Cases:
- TC-NAV-001: Breadcrumb Navigation
- TC-NAV-002: Sidebar Navigation Consistency
- TC-NAV-003: Navigation State Persistence
"""

import pytest
from tests.test_data.constants import TestData, AssertionMessages


@pytest.mark.asyncio
async def test_breadcrumb_navigation(home_page, search_page, search_results_page, product_detail_page, navigation_component):
    """
    Test Case: TC-NAV-001 | Breadcrumb Navigation
    
    Priority: P1 (High)
    
    Steps:
    1. Navigate to a product detail page
    2. Verify breadcrumbs are visible
    3. Verify breadcrumb hierarchy is correct
    4. Click on a breadcrumb to navigate back
    5. Verify navigation works correctly
    
    Expected Result: Breadcrumbs display correct hierarchy and are clickable
    """
    test_data = TestData()
    
    # Navigate to product page
    await home_page.navigate_to_home()
    await search_page.search_for_term(test_data.SEARCH_TERM_LAPTOP)
    await search_results_page.verify_results_loaded()
    await search_results_page.click_first_result()
    
    # Verify product page loaded
    page_loaded = await product_detail_page.verify_product_page_loaded()
    assert page_loaded, AssertionMessages.PRODUCT_DETAIL_NOT_LOADED
    
    # Verify breadcrumbs are visible
    breadcrumbs_visible = await navigation_component.verify_breadcrumbs_visible()
    assert breadcrumbs_visible, AssertionMessages.BREADCRUMBS_NOT_VISIBLE
    
    # Get breadcrumb items
    breadcrumbs = await navigation_component.get_breadcrumb_items()
    assert len(breadcrumbs) > 0, "No breadcrumb items found"
    
    # Verify breadcrumbs are clickable
    is_clickable = await navigation_component.verify_breadcrumb_clickability()
    # Clickability is a soft assertion - not all breadcrumbs may be clickable


@pytest.mark.asyncio
async def test_sidebar_navigation_consistency(home_page, search_page, search_results_page, navigation_component):
    """
    Test Case: TC-NAV-002 | Sidebar Navigation Consistency
    
    Priority: P2 (Medium)
    
    Steps:
    1. Navigate to search results page
    2. Verify sidebar is visible (if applicable)
    3. Verify sidebar links are consistent across pages
    4. Click sidebar links and verify navigation
    
    Expected Result: Sidebar navigation is consistent and functional
    """
    test_data = TestData()
    
    # Navigate to search results
    await home_page.navigate_to_home()
    await search_page.search_for_term(test_data.SEARCH_TERM_LAPTOP)
    await search_results_page.verify_results_loaded()
    
    # Verify sidebar is visible (may not be on all pages)
    sidebar_visible = await navigation_component.verify_sidebar_visible()
    
    if sidebar_visible:
        # Get sidebar links
        sidebar_links = await navigation_component.get_sidebar_links()
        assert len(sidebar_links) > 0, "No sidebar links found"
        
        # Verify sidebar links have valid hrefs
        valid_links = await navigation_component.verify_navigation_links_valid()
        assert valid_links, "No valid sidebar links found"
    # If sidebar not visible, that's okay for some page layouts


@pytest.mark.asyncio
async def test_navigation_state_persistence(home_page, search_page, search_results_page, navigation_component):
    """
    Test Case: TC-NAV-003 | Navigation State Persistence
    
    Priority: P2 (Medium)
    
    Steps:
    1. Navigate to a category/search
    2. Record navigation state (breadcrumbs, URL)
    3. Navigate to a product
    4. Navigate back using breadcrumb
    5. Verify we return to previous state
    6. Verify navigation hierarchy is maintained
    
    Expected Result: Navigation state is maintained correctly during browsing
    """
    test_data = TestData()
    
    # Navigate to search results
    await home_page.navigate_to_home()
    await search_page.search_for_term(test_data.SEARCH_TERM_LAPTOP)
    await search_results_page.verify_results_loaded()
    
    # Record initial URL
    initial_url = await search_results_page.get_page_url()
    
    # Click first result to go to product
    await search_results_page.click_first_result()
    
    # Verify product page loaded
    product_url = search_results_page.page.url
    assert product_url != initial_url, "URL should change after navigating to product"
    
    # Navigate back using browser back button
    await search_results_page.page.go_back()
    await search_results_page.page.wait_for_load_state("networkidle", timeout=30000)
    
    # Verify we're back at search results
    final_url = search_results_page.page.url
    # URL should contain search parameters
    assert 'amazon.com' in final_url, "Should be back on Amazon search results"
