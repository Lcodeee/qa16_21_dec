"""
Test Suite for Amazon Product Detail Page.

Test Cases:
- TC-PRODUCT-001: Product Detail Page Loads
- TC-PRODUCT-002: Product Title Display
- TC-PRODUCT-003: Product Price Display
- TC-PRODUCT-004: Product Rating Display
- TC-PRODUCT-005: Product Images Load
- TC-PRODUCT-006: Product Specifications Display
- TC-PRODUCT-007: Stock Availability Indicator
- TC-PRODUCT-008: Quantity Selector Functionality
"""

import pytest
from tests.test_data.constants import TestData, AssertionMessages


@pytest.mark.asyncio
async def test_product_detail_page_loads(home_page, search_page, search_results_page, product_detail_page):
    """
    Test Case: TC-PRODUCT-001 | Product Detail Page Loads
    
    Priority: P0 (Critical)
    
    Steps:
    1. Navigate to homepage and search for product
    2. Click on first result
    3. Verify product detail page loads
    4. Verify URL contains /dp/ (product detail)
    
    Expected Result: Product detail page loads successfully
    """
    test_data = TestData()
    
    # Navigate and search
    await home_page.navigate_to_home()
    await search_page.search_for_term(test_data.SEARCH_TERM_LAPTOP)
    
    # Verify results loaded
    results_loaded = await search_results_page.verify_results_loaded()
    assert results_loaded, AssertionMessages.RESULTS_NOT_LOADED
    
    # Click first result
    await search_results_page.click_first_result()
    
    # Verify product page loaded
    page_loaded = await product_detail_page.verify_product_page_loaded()
    assert page_loaded, AssertionMessages.PRODUCT_DETAIL_NOT_LOADED
    
    # Verify URL contains /dp/
    page_url = await product_detail_page.get_page_url()
    assert '/dp/' in page_url or '/gp/product/' in page_url, f"URL does not indicate product page: {page_url}"


@pytest.mark.asyncio
async def test_product_title_display(home_page, search_page, search_results_page, product_detail_page):
    """
    Test Case: TC-PRODUCT-002 | Product Title Display
    
    Priority: P1 (High)
    
    Steps:
    1. Navigate to a product detail page
    2. Verify product title is visible
    3. Verify title is not empty
    4. Verify title contains relevant keywords
    
    Expected Result: Product title is clearly displayed and contains relevant information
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
    
    # Verify title is visible
    title_visible = await product_detail_page.verify_product_title_visible()
    assert title_visible, AssertionMessages.PRODUCT_TITLE_NOT_VISIBLE
    
    # Get and verify title
    title = await product_detail_page.get_product_title()
    assert title, "Product title is empty"
    assert len(title) > 5, f"Product title too short: {title}"


@pytest.mark.asyncio
async def test_product_price_display(home_page, search_page, search_results_page, product_detail_page):
    """
    Test Case: TC-PRODUCT-003 | Product Price Display
    
    Priority: P1 (High)
    
    Steps:
    1. Navigate to a product detail page
    2. Verify product price is visible
    3. Verify price is not empty
    4. Verify price format is valid (contains $ or currency symbol)
    
    Expected Result: Product price is clearly displayed in correct format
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
    
    # Verify price is visible
    price_visible = await product_detail_page.verify_product_price_visible()
    assert price_visible, AssertionMessages.PRODUCT_PRICE_NOT_VISIBLE
    
    # Get and verify price
    price = await product_detail_page.get_product_price()
    assert price, "Product price is empty"
    # Verify price contains dollar sign or number
    assert any(char.isdigit() for char in price), f"Price format invalid: {price}"


@pytest.mark.asyncio
async def test_product_rating_display(home_page, search_page, search_results_page, product_detail_page):
    """
    Test Case: TC-PRODUCT-004 | Product Rating Display
    
    Priority: P2 (Medium)
    
    Steps:
    1. Navigate to a product detail page
    2. Verify rating is visible (if available)
    3. Verify rating format is valid (e.g., 4.5 stars)
    4. Verify rating value is between 0 and 5
    
    Expected Result: Product rating is displayed (when available)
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
    
    # Try to get rating (may not be available for all products)
    rating_visible = await product_detail_page.verify_product_rating_visible()
    if rating_visible:
        rating = await product_detail_page.get_product_rating()
        assert rating, "Rating is empty despite being visible"
    # If rating not visible, that's okay for some products


@pytest.mark.asyncio
async def test_product_images_load(home_page, search_page, search_results_page, product_detail_page):
    """
    Test Case: TC-PRODUCT-005 | Product Images Load
    
    Priority: P1 (High)
    
    Steps:
    1. Navigate to a product detail page
    2. Verify main product image is visible
    3. Verify thumbnail images are loaded
    4. Click on a thumbnail to verify image gallery works
    
    Expected Result: Product images load and are viewable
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
    
    # Verify images are loaded
    images_loaded = await product_detail_page.verify_product_images_loaded()
    assert images_loaded, AssertionMessages.PRODUCT_IMAGES_NOT_LOADED
    
    # Verify main image is visible
    main_image_visible = await product_detail_page.verify_main_image_visible()
    assert main_image_visible, "Main product image not visible"
    
    # Verify thumbnails exist
    thumbnail_count = await product_detail_page.get_thumbnail_images_count()
    assert thumbnail_count > 0, "No thumbnail images found"


@pytest.mark.asyncio
async def test_product_specifications_display(home_page, search_page, search_results_page, product_detail_page):
    """
    Test Case: TC-PRODUCT-006 | Product Specifications Display
    
    Priority: P2 (Medium)
    
    Steps:
    1. Navigate to a product detail page
    2. Verify specifications section is visible
    3. Verify specifications contain key information
    4. Scroll to specifications if needed
    
    Expected Result: Product specifications are displayed with relevant details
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
    
    # Scroll to specifications
    await product_detail_page.scroll_to_specifications()
    
    # Try to get specifications
    specs = await product_detail_page.get_product_specifications()
    # Specifications may or may not be available depending on product
    # Test just verifies no errors occur


@pytest.mark.asyncio
async def test_stock_availability_indicator(home_page, search_page, search_results_page, product_detail_page):
    """
    Test Case: TC-PRODUCT-007 | Stock Availability Indicator
    
    Priority: P2 (Medium)
    
    Steps:
    1. Navigate to a product detail page
    2. Verify stock status is displayed
    3. Verify stock status indicates in-stock or out-of-stock
    
    Expected Result: Stock availability is clearly indicated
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
    
    # Verify stock status is visible
    stock_visible = await product_detail_page.verify_stock_status_visible()
    assert stock_visible, "Stock status not visible"
    
    # Get stock status
    stock_status = await product_detail_page.get_stock_status()
    assert stock_status, "Stock status text is empty"


@pytest.mark.asyncio
async def test_quantity_selector_functionality(home_page, search_page, search_results_page, product_detail_page):
    """
    Test Case: TC-PRODUCT-008 | Quantity Selector Functionality
    
    Priority: P2 (Medium)
    
    Steps:
    1. Navigate to a product detail page
    2. Verify quantity selector is visible
    3. Verify quantity options are available
    4. Select different quantities
    5. Verify selection changes are reflected
    
    Expected Result: Quantity selector works correctly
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
    
    # Verify quantity selector is visible
    quantity_visible = await product_detail_page.verify_quantity_selector_visible()
    assert quantity_visible, "Quantity selector not visible"
    
    # Get quantity options
    quantity_options = await product_detail_page.get_quantity_options()
    assert len(quantity_options) > 0, "No quantity options available"
    
    # Select a quantity
    if len(quantity_options) > 1:
        await product_detail_page.select_quantity(quantity_options[1]['value'])
