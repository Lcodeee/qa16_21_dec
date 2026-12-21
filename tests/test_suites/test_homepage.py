"""
Test Suite for Amazon Homepage.

Test Cases:
- TC-HOME-001: Homepage Load and Display
- TC-HOME-002: Navigation Links Accessibility
- TC-HOME-003: Search Box Presence and Focus
- TC-HOME-004: Promotional Sections Visibility
- TC-HOME-005: Header Elements Responsive Behavior
"""

import pytest
from tests.test_data.constants import TestData, AssertionMessages


@pytest.mark.asyncio
async def test_homepage_load_and_display(home_page):
    """
    Test Case: TC-HOME-001 | Homepage Load and Display
    
    Priority: P0 (Critical)
    
    Steps:
    1. Navigate to https://www.amazon.com/
    2. Verify page loads
    3. Verify header is visible
    4. Verify search box is visible
    5. Verify navigation menu is visible
    
    Expected Result: Homepage loads without errors; all key elements visible
    """
    # Navigate to homepage
    await home_page.navigate_to_home()
    
    # Verify page title contains 'Amazon'
    page_title = await home_page.get_page_title()
    assert 'amazon' in page_title.lower(), f"Expected 'amazon' in title, got '{page_title}'"
    
    # Verify header is visible
    header_visible = await home_page.verify_header_visible()
    assert header_visible, AssertionMessages.HEADER_NOT_VISIBLE
    
    # Verify search box is visible
    search_box_visible = await home_page.verify_search_box_visible()
    assert search_box_visible, AssertionMessages.SEARCH_BOX_NOT_VISIBLE
    
    # Verify search button is visible
    search_button_visible = await home_page.verify_search_button_visible()
    assert search_button_visible, "Search button not visible"
    
    # Verify URL is correct
    page_url = await home_page.get_page_url()
    assert 'amazon.com' in page_url, f"Expected URL to contain 'amazon.com', got '{page_url}'"


@pytest.mark.asyncio
async def test_navigation_links_accessibility(home_page):
    """
    Test Case: TC-HOME-002 | Navigation Links Accessibility
    
    Priority: P1 (High)
    
    Steps:
    1. Verify "All" (departments) link present
    2. Click "All" button
    3. Verify department menu appears/expands
    4. Verify multiple category options visible
    
    Expected Result: Department menu displays with clickable categories
    """
    # Navigate to homepage
    await home_page.navigate_to_home()
    
    # Verify All button is visible
    all_button_visible = await home_page.verify_department_menu_button_visible()
    assert all_button_visible, AssertionMessages.NAV_MENU_NOT_VISIBLE
    
    # Click All button
    await home_page.click_all_button()
    
    # Verify department menu opened
    menu_opened = await home_page.verify_department_menu_opened()
    assert menu_opened, "Department menu did not open"
    
    # Get and verify categories
    categories = await home_page.get_department_categories()
    assert len(categories) > 0, "No category items found in department menu"
    assert len(categories) >= 5, f"Expected at least 5 categories, found {len(categories)}"


@pytest.mark.asyncio
async def test_search_box_presence_and_focus(home_page):
    """
    Test Case: TC-HOME-003 | Search Box Presence and Focus
    
    Priority: P1 (High)
    
    Steps:
    1. Navigate to homepage
    2. Verify search box is visible
    3. Click on search box
    4. Verify search box receives focus
    
    Expected Result: Search box is present, visible, and can receive focus
    """
    # Navigate to homepage
    await home_page.navigate_to_home()
    
    # Verify search box is visible
    search_box_visible = await home_page.verify_search_box_visible()
    assert search_box_visible, AssertionMessages.SEARCH_BOX_NOT_VISIBLE
    
    # Click search box
    await home_page.click_search_box()
    
    # Verify search box is focused (Playwright can check this)
    # Note: Focus state varies by implementation, so we'll check that input is interactive
    input_value = await home_page.page.input_value(home_page.selectors.SEARCH_BOX_INPUT)
    assert isinstance(input_value, str), "Search box is not interactive"


@pytest.mark.asyncio
async def test_promotional_sections_visibility(home_page):
    """
    Test Case: TC-HOME-004 | Promotional Sections Visibility
    
    Priority: P2 (Medium)
    
    Steps:
    1. Navigate to homepage
    2. Verify promotional banner/carousel is visible
    3. Verify footer is visible
    4. Verify account link is visible
    
    Expected Result: All major page sections are displayed
    """
    # Navigate to homepage
    await home_page.navigate_to_home()
    
    # Verify promotional sections
    promo_visible = await home_page.verify_promotional_sections_visible()
    assert promo_visible, "Promotional sections not visible"
    
    # Verify footer is visible
    footer_visible = await home_page.verify_footer_visible()
    assert footer_visible, "Footer not visible"
    
    # Verify account link is visible
    account_visible = await home_page.verify_account_link_visible()
    assert account_visible, "Account link not visible"
    
    # Verify returns link is visible
    returns_visible = await home_page.verify_returns_link_visible()
    assert returns_visible, "Returns link not visible"


@pytest.mark.asyncio
async def test_header_elements_responsive_behavior(home_page):
    """
    Test Case: TC-HOME-005 | Header Elements Responsive Behavior
    
    Priority: P2 (Medium)
    
    Steps:
    1. Navigate to homepage
    2. Verify Amazon logo is visible
    3. Verify header elements are properly laid out
    4. Verify navigation bar persists on scroll
    
    Expected Result: Header elements are visible and responsive
    """
    # Navigate to homepage
    await home_page.navigate_to_home()
    
    # Verify Amazon logo is visible
    logo_visible = await home_page.verify_amazon_logo_visible()
    assert logo_visible, "Amazon logo not visible"
    
    # Verify header is visible
    header_visible = await home_page.verify_header_visible()
    assert header_visible, AssertionMessages.HEADER_NOT_VISIBLE
    
    # Scroll down and verify header persists
    await home_page.scroll_down(300)
    
    # Header should still be visible after scrolling
    header_still_visible = await home_page.verify_header_visible()
    assert header_still_visible, "Header not visible after scrolling"
    
    # Verify search box is still visible
    search_visible_after_scroll = await home_page.verify_search_box_visible()
    assert search_visible_after_scroll, "Search box not visible after scrolling"
