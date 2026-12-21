import pytest
import os
from pathlib import Path
from datetime import datetime
from playwright.async_api import async_playwright
from config.settings import settings
from tests.utils.logger import logger
from tests.pages.home_page import HomePage
from tests.pages.search_page import SearchPage
from tests.pages.search_results_page import SearchResultsPage
from tests.pages.product_detail_page import ProductDetailPage
from tests.pages.navigation_component import NavigationComponent

settings.ensure_directories()

@pytest.fixture(scope="session")
def event_loop():
    """Create an instance of the default event loop for the test session."""
    import asyncio
    loop = asyncio.get_event_loop_policy().new_event_loop()
    yield loop
    loop.close()

@pytest.fixture(scope="function")
async def browser():
    """Provide a Playwright browser instance for each test."""
    async with async_playwright() as p:
        browser = await p[settings.BROWSER_TYPE].launch(headless=settings.HEADLESS_MODE)
        yield browser
        await browser.close()

@pytest.fixture(scope="function")
async def context(browser):
    """Provide a Playwright browser context for each test."""
    context = await browser.new_context()
    yield context
    await context.close()

@pytest.fixture(scope="function")
async def page(context):
    """Provide a Playwright page for each test."""
    page = await context.new_page()
    
    if settings.TRACE_ENABLED:
        trace_file = os.path.join(
            settings.TRACE_DIR,
            f"{datetime.now().strftime('%Y%m%d_%H%M%S')}.trace"
        )
        await page.context.tracing.start(screenshots=True, snapshots=True)
    
    yield page
    
    if settings.TRACE_ENABLED:
        await page.context.tracing.stop(path=trace_file)
    
    await page.close()

# Page Object Fixtures
@pytest.fixture(scope="function")
async def home_page(page):
    """Provide HomePage instance."""
    return HomePage(page)

@pytest.fixture(scope="function")
async def search_page(page):
    """Provide SearchPage instance."""
    return SearchPage(page)

@pytest.fixture(scope="function")
async def search_results_page(page):
    """Provide SearchResultsPage instance."""
    return SearchResultsPage(page)

@pytest.fixture(scope="function")
async def product_detail_page(page):
    """Provide ProductDetailPage instance."""
    return ProductDetailPage(page)

@pytest.fixture(scope="function")
async def navigation_component(page):
    """Provide NavigationComponent instance."""
    return NavigationComponent(page)

@pytest.fixture(autouse=True)
def test_logger(request):
    """Automatically log test execution."""
    logger.info(f"Starting test: {request.node.name}")
    yield
    logger.info(f"Completed test: {request.node.name}")

