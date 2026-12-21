"""
ProductDetailPage Page Object Model.
Represents the Amazon product detail page.
"""

from playwright.async_api import Page
from tests.pages.base_page import BasePage
from tests.test_data.constants import ProductDetailPageSelectors, TestData, AssertionMessages, TIMEOUT_LONG
from tests.utils.logger import logger


class ProductDetailPage(BasePage):
    """Page Object for Amazon product detail page."""
    
    def __init__(self, page: Page):
        super().__init__(page)
        self.selectors = ProductDetailPageSelectors()
        self.test_data = TestData()
    
    async def navigate_to_product(self, asin: str):
        """Navigate to a product by ASIN."""
        url = f"https://www.amazon.com/dp/{asin}"
        logger.info(f"Navigating to product: {url}")
        await self.navigate_to(url)
    
    async def verify_product_page_loaded(self, timeout: int = TIMEOUT_LONG) -> bool:
        """Verify that the product detail page has loaded."""
        try:
            await self.wait_for_element(self.selectors.PRODUCT_TITLE, timeout=timeout)
            logger.info("Product detail page loaded successfully")
            return True
        except Exception as e:
            logger.warning(f"Product page did not load: {e}")
            return False
    
    async def get_product_title(self) -> str:
        """Get the product title."""
        try:
            title = await self.get_text(self.selectors.PRODUCT_TITLE)
            logger.info(f"Product title: '{title}'")
            return title
        except Exception as e:
            logger.error(f"Error getting product title: {e}")
            return ""
    
    async def verify_product_title_visible(self) -> bool:
        """Verify that the product title is visible."""
        try:
            is_visible = await self.is_visible(self.selectors.PRODUCT_TITLE)
            logger.info(f"Product title visible: {is_visible}")
            return is_visible
        except Exception as e:
            logger.error(f"Error checking product title visibility: {e}")
            return False
    
    async def get_product_price(self) -> str:
        """Get the product price."""
        try:
            price = await self.get_text(self.selectors.PRODUCT_PRICE)
            logger.info(f"Product price: '{price}'")
            return price
        except Exception as e:
            logger.error(f"Error getting product price: {e}")
            return ""
    
    async def verify_product_price_visible(self) -> bool:
        """Verify that the product price is visible."""
        try:
            is_visible = await self.is_visible(self.selectors.PRODUCT_PRICE)
            logger.info(f"Product price visible: {is_visible}")
            return is_visible
        except Exception as e:
            logger.error(f"Error checking product price visibility: {e}")
            return False
    
    async def get_product_rating(self) -> str:
        """Get the product rating."""
        try:
            rating = await self.get_text(self.selectors.PRODUCT_RATING)
            logger.info(f"Product rating: '{rating}'")
            return rating
        except Exception as e:
            logger.error(f"Error getting product rating: {e}")
            return ""
    
    async def verify_product_rating_visible(self) -> bool:
        """Verify that the product rating is visible."""
        try:
            is_visible = await self.is_visible(self.selectors.PRODUCT_RATING)
            logger.info(f"Product rating visible: {is_visible}")
            return is_visible
        except Exception as e:
            logger.error(f"Error checking product rating visibility: {e}")
            return False
    
    async def verify_product_images_loaded(self) -> bool:
        """Verify that product images are loaded."""
        try:
            images = await self.page.locator(self.selectors.PRODUCT_IMAGE_CONTAINER).all()
            loaded_images = 0
            for image in images:
                try:
                    is_visible = await image.is_visible()
                    if is_visible:
                        loaded_images += 1
                except Exception as e:
                    logger.debug(f"Error checking image: {e}")
                    continue
            
            has_images = loaded_images > 0
            logger.info(f"Product images loaded: {has_images} ({loaded_images} visible)")
            return has_images
        except Exception as e:
            logger.error(f"Error checking product images: {e}")
            return False
    
    async def verify_main_image_visible(self) -> bool:
        """Verify that the main product image is visible."""
        try:
            is_visible = await self.is_visible(self.selectors.MAIN_IMAGE)
            logger.info(f"Main product image visible: {is_visible}")
            return is_visible
        except Exception as e:
            logger.error(f"Error checking main image visibility: {e}")
            return False
    
    async def get_thumbnail_images_count(self) -> int:
        """Get the number of thumbnail images."""
        try:
            thumbnails = await self.page.locator(self.selectors.THUMBNAIL_IMAGES).all()
            count = len(thumbnails)
            logger.info(f"Number of thumbnail images: {count}")
            return count
        except Exception as e:
            logger.error(f"Error getting thumbnail images count: {e}")
            return 0
    
    async def click_thumbnail_image(self, index: int):
        """Click on a thumbnail image by index."""
        logger.info(f"Clicking thumbnail image at index {index}")
        try:
            thumbnails = await self.page.locator(self.selectors.THUMBNAIL_IMAGES).all()
            if index < len(thumbnails):
                await thumbnails[index].click()
                logger.info(f"Thumbnail {index} clicked")
            else:
                logger.warning(f"Thumbnail index {index} out of range (total: {len(thumbnails)})")
        except Exception as e:
            logger.error(f"Error clicking thumbnail: {e}")
    
    async def get_product_specifications(self) -> dict:
        """Get product specifications as a dictionary."""
        try:
            spec_rows = await self.page.locator(self.selectors.SPEC_ROWS).all()
            specifications = {}
            
            for row in spec_rows:
                try:
                    cells = await row.locator("td, th").all()
                    if len(cells) >= 2:
                        key = await cells[0].text_content()
                        value = await cells[1].text_content()
                        if key and value:
                            specifications[key.strip()] = value.strip()
                except Exception as e:
                    logger.debug(f"Error parsing specification row: {e}")
                    continue
            
            logger.info(f"Found {len(specifications)} specifications")
            return specifications
        except Exception as e:
            logger.error(f"Error getting product specifications: {e}")
            return {}
    
    async def verify_specifications_available(self) -> bool:
        """Verify that product specifications are available."""
        specifications = await self.get_product_specifications()
        has_specs = len(specifications) > 0
        logger.info(f"Product specifications available: {has_specs}")
        return has_specs
    
    async def get_stock_status(self) -> str:
        """Get the stock availability status."""
        try:
            stock_text = await self.get_text(self.selectors.STOCK_STATUS)
            logger.info(f"Stock status: '{stock_text}'")
            return stock_text
        except Exception as e:
            logger.error(f"Error getting stock status: {e}")
            return ""
    
    async def verify_stock_status_visible(self) -> bool:
        """Verify that the stock status is visible."""
        try:
            is_visible = await self.is_visible(self.selectors.STOCK_STATUS)
            logger.info(f"Stock status visible: {is_visible}")
            return is_visible
        except Exception as e:
            logger.error(f"Error checking stock status visibility: {e}")
            return False
    
    async def verify_in_stock(self) -> bool:
        """Check if the product is in stock."""
        stock_status = await self.get_stock_status()
        in_stock = "in stock" in stock_status.lower()
        logger.info(f"Product in stock: {in_stock}")
        return in_stock
    
    async def get_quantity_options(self) -> list:
        """Get available quantity options."""
        try:
            quantity_dropdown = self.page.locator(self.selectors.QUANTITY_SELECTOR)
            options = await quantity_dropdown.locator("option").all()
            quantities = []
            for option in options:
                value = await option.get_attribute("value")
                text = await option.text_content()
                if value and text:
                    quantities.append({"value": value, "text": text.strip()})
            logger.info(f"Found {len(quantities)} quantity options")
            return quantities
        except Exception as e:
            logger.error(f"Error getting quantity options: {e}")
            return []
    
    async def select_quantity(self, quantity: int):
        """Select a specific quantity."""
        logger.info(f"Selecting quantity: {quantity}")
        try:
            await self.page.select_option(self.selectors.QUANTITY_SELECTOR, str(quantity))
            logger.info(f"Quantity {quantity} selected")
        except Exception as e:
            logger.error(f"Error selecting quantity: {e}")
    
    async def verify_add_to_cart_button_visible(self) -> bool:
        """Verify that the Add to Cart button is visible."""
        try:
            is_visible = await self.is_visible(self.selectors.ADD_TO_CART_BUTTON)
            logger.info(f"Add to Cart button visible: {is_visible}")
            return is_visible
        except Exception as e:
            logger.error(f"Error checking Add to Cart button visibility: {e}")
            return False
    
    async def verify_breadcrumbs_visible(self) -> bool:
        """Verify that breadcrumbs are visible."""
        try:
            is_visible = await self.is_visible(self.selectors.BREADCRUMBS)
            logger.info(f"Breadcrumbs visible: {is_visible}")
            return is_visible
        except Exception as e:
            logger.error(f"Error checking breadcrumbs visibility: {e}")
            return False
    
    async def get_breadcrumbs(self) -> list:
        """Get breadcrumb navigation items."""
        try:
            breadcrumb_items = await self.page.locator(self.selectors.BREADCRUMB_ITEMS).all()
            breadcrumbs = []
            for item in breadcrumb_items:
                text = await item.text_content()
                if text:
                    breadcrumbs.append(text.strip())
            logger.info(f"Found {len(breadcrumbs)} breadcrumb items")
            return breadcrumbs
        except Exception as e:
            logger.error(f"Error getting breadcrumbs: {e}")
            return []
    
    async def click_breadcrumb_by_text(self, text: str):
        """Click on a breadcrumb by its text."""
        logger.info(f"Clicking breadcrumb: '{text}'")
        try:
            breadcrumb_items = await self.page.locator(self.selectors.BREADCRUMB_ITEMS).all()
            for item in breadcrumb_items:
                item_text = await item.text_content()
                if item_text and text in item_text:
                    await item.click()
                    await self.page.wait_for_load_state("networkidle", timeout=self.timeout)
                    logger.info(f"Breadcrumb clicked: '{text}'")
                    return True
            logger.warning(f"Breadcrumb with text '{text}' not found")
            return False
        except Exception as e:
            logger.error(f"Error clicking breadcrumb: {e}")
            return False
    
    async def scroll_to_specifications(self):
        """Scroll to the specifications section."""
        logger.info("Scrolling to specifications section")
        try:
            spec_element = self.page.locator(self.selectors.SPECIFICATIONS_TABLE).first
            await spec_element.scroll_into_view_if_needed()
        except Exception as e:
            logger.warning(f"Could not scroll to specifications: {e}")
