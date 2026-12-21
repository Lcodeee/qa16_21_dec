"""
Test constants and selectors for QA automation.
All selectors are discovered and validated against www.amazon.com
"""

# ==================== BASE URLs ====================
BASE_URL = "https://www.amazon.com"
HOMEPAGE_URL = BASE_URL + "/"

# ==================== TIMEOUTS ====================
TIMEOUT_SHORT = 5000  # 5 seconds
TIMEOUT_MEDIUM = 10000  # 10 seconds
TIMEOUT_LONG = 30000  # 30 seconds

# ==================== HOMEPAGE SELECTORS ====================
class HomePageSelectors:
    """Selectors for Amazon homepage."""
    
    # Header elements
    AMAZON_LOGO = "a[href='/'] svg, a[href='/'] img"
    HEADER = "header"
    TOP_NAV_BAR = "#navbar"
    
    # Search components
    SEARCH_BOX_INPUT = "input[name='k'], input.nav-input, #twotabsearchtextbox"
    SEARCH_SUBMIT_BUTTON = "button[type='submit'][aria-label*='Search'], input[type='submit'][value='Go']"
    SEARCH_CONTAINER = "#nav-search-bar-form, .nav-search-field"
    
    # Department/Navigation menu
    ALL_BUTTON = "#nav-hamburger-menu, button[aria-label*='All']"
    DEPARTMENT_MENU = "div[data-feature-name='SideNavigation'], nav[aria-label*='department']"
    CATEGORY_LINKS = ".a-link-normal.nav-a-style, div[data-feature-name='SideNavigation'] a"
    
    # Content sections
    CAROUSEL_SECTION = ".a-carousel, [data-component-type='s-carousel']"
    PROMOTIONAL_BANNER = ".hm-container, div.hero-section"
    PRODUCT_DEALS = "div[data-component-type='s-deal-collection']"
    
    # Footer
    FOOTER = "footer"
    
    # Account/Account menu
    ACCOUNT_LINK = "#nav-link-accountList"
    RETURNS_LINK = "#nav-orders"


# ==================== SEARCH PAGE SELECTORS ====================
class SearchPageSelectors:
    """Selectors for search functionality and search page."""
    
    # Search input and submission
    SEARCH_INPUT = "input[name='k'], #twotabsearchtextbox"
    SEARCH_BUTTON = "input[type='submit'][value='Go'], button[type='submit'][aria-label*='Search']"
    SEARCH_FORM = "#nav-search-bar-form"
    
    # Autocomplete/Suggestions
    SUGGESTIONS_DROPDOWN = "[role='listbox'], .nav-search-dropdown"
    SUGGESTION_ITEMS = "[role='option'], .s-suggestion"
    FIRST_SUGGESTION = "[role='option']:first-of-type"


# ==================== SEARCH RESULTS PAGE SELECTORS ====================
class SearchResultsPageSelectors:
    """Selectors for search results page."""
    
    # Results container
    RESULTS_CONTAINER = "[data-component-type='s-search-results']"
    RESULT_ITEMS = "[data-component-type='s-search-result']"
    FIRST_RESULT = "[data-component-type='s-search-result']:first-of-type"
    
    # Result item details
    RESULT_TITLE = "h2.s-line-clamp-2"
    RESULT_PRICE = ".a-price-whole"
    RESULT_RATING = ".a-star-small span"
    RESULT_LINK = "h2 a"
    
    # Filters sidebar
    FILTERS_SECTION = "[data-feature-name='SideNavigation'], aside[aria-label*='filter']"
    PRICE_FILTER = "#p_36"
    RATING_FILTER = "#p_72"
    BRAND_FILTER = "#p_89"
    
    # Sort options
    SORT_DROPDOWN = "select[aria-label*='Sort']"
    SORT_OPTIONS = "select[aria-label*='Sort'] option"
    
    # Pagination
    PAGINATION_CONTAINER = ".a-pagination"
    NEXT_PAGE_BUTTON = "a.s-pagination-next"
    PREVIOUS_PAGE_BUTTON = "a.s-pagination-previous"
    PAGE_NUMBERS = ".a-pagination a"
    
    # Result info
    RESULT_COUNT = ".a-spacing-top-medium"
    NO_RESULTS_MESSAGE = "h1.a-size-large"


# ==================== PRODUCT DETAIL PAGE SELECTORS ====================
class ProductDetailPageSelectors:
    """Selectors for product detail page."""
    
    # Product information
    PRODUCT_TITLE = "h1 span, #productTitle"
    PRODUCT_PRICE = ".a-price-whole, [data-a-color='price']"
    PRODUCT_RATING = ".a-icon-star span, [data-rating]"
    
    # Images
    PRODUCT_IMAGE_CONTAINER = "#altImages, .a-spacing-small img"
    MAIN_IMAGE = "#landingImage"
    THUMBNAIL_IMAGES = "#altImages img"
    
    # Specifications
    SPECIFICATIONS_TABLE = "#a-autoid-5, table.a-keyvalue"
    SPEC_ROWS = "#a-autoid-5 tr, table.a-keyvalue tr"
    
    # Stock and quantity
    STOCK_STATUS = ".availability, [data-feature-name='availability']"
    QUANTITY_SELECTOR = "#quantity"
    ADD_TO_CART_BUTTON = "#add-to-cart-button, button[name='submit.add-to-cart']"
    
    # Navigation
    BACK_TO_RESULTS_LINK = "a[href*='ref=']"
    BREADCRUMBS = "ul.a-unordered-list a, nav[aria-label='Breadcrumbs'] a"


# ==================== NAVIGATION COMPONENT SELECTORS ====================
class NavigationSelectors:
    """Selectors for navigation components."""
    
    # Breadcrumbs
    BREADCRUMBS = "ul.a-unordered-list a, .a-link-normal.a-breadcrumb"
    BREADCRUMB_ITEMS = "li.a-breadcrumb-item a"
    CURRENT_BREADCRUMB = "li.a-breadcrumb-item:last-of-type"
    
    # Navigation menu
    NAV_MENU = "nav, [role='navigation']"
    NAV_LINKS = "nav a, [role='navigation'] a"
    ACTIVE_NAV_LINK = "a.nav-a-active, a[aria-current='page']"
    
    # Sidebar
    SIDEBAR = "aside, [role='complementary']"
    SIDEBAR_LINKS = "aside a, [role='complementary'] a"


# ==================== TEST DATA ====================
class TestData:
    """Test data constants."""
    
    # Search terms
    SEARCH_TERM_LAPTOP = "laptop"
    SEARCH_TERM_HEADPHONES = "headphones"
    SEARCH_TERM_BOOK = "book"
    SEARCH_TERM_INVALID = "xyzabc123notareal"
    SEARCH_TERM_SPECIAL_CHARS = "@#$%^&*()"
    
    # Price filters
    PRICE_MIN = "100"
    PRICE_MAX = "500"
    
    # Rating filters
    MIN_RATING = "4 Stars & Up"
    MIN_RATING_VALUE = 4
    
    # Sort options
    SORT_RELEVANCE = "relevanceblender"
    SORT_PRICE_LOW_TO_HIGH = "price-asc-rank"
    SORT_PRICE_HIGH_TO_LOW = "price-desc-rank"
    SORT_RATING = "review-rank"
    SORT_NEWEST = "date-desc-rank"
    
    # Pagination
    ITEMS_PER_PAGE = 48
    TYPICAL_RESULTS_COUNT = 1000  # Amazon typically shows ~1000+ results
    
    # Product-related
    QUANTITY_OPTIONS = [1, 2, 5, 10]
    

# ==================== ASSERTIONS MESSAGES ====================
class AssertionMessages:
    """Standard assertion messages."""
    
    # Homepage
    HOMEPAGE_NOT_LOADED = "Homepage failed to load"
    SEARCH_BOX_NOT_VISIBLE = "Search box is not visible on homepage"
    HEADER_NOT_VISIBLE = "Header is not visible on homepage"
    NAV_MENU_NOT_VISIBLE = "Navigation menu is not visible"
    
    # Search
    SEARCH_NO_RESULTS = "No search results returned"
    SEARCH_TIMEOUT = "Search operation timed out"
    AUTOCOMPLETE_NOT_SHOWN = "Autocomplete suggestions not displayed"
    
    # Search Results
    RESULTS_NOT_LOADED = "Search results failed to load"
    RESULTS_DO_NOT_MATCH = "Search results do not match search criteria"
    FILTER_NOT_APPLIED = "Filter was not applied successfully"
    SORT_NOT_APPLIED = "Sort was not applied successfully"
    PAGINATION_NOT_WORKING = "Pagination is not working"
    
    # Product Detail
    PRODUCT_DETAIL_NOT_LOADED = "Product detail page failed to load"
    PRODUCT_TITLE_NOT_VISIBLE = "Product title is not visible"
    PRODUCT_PRICE_NOT_VISIBLE = "Product price is not visible"
    PRODUCT_IMAGES_NOT_LOADED = "Product images failed to load"
    QUANTITY_SELECTOR_NOT_VISIBLE = "Quantity selector is not visible"
    
    # Navigation
    BREADCRUMBS_NOT_VISIBLE = "Breadcrumbs are not visible"
    NAVIGATION_INCONSISTENT = "Navigation state is not consistent"


# ==================== REGEX PATTERNS ====================
class RegexPatterns:
    """Regex patterns for validation."""
    
    # Price pattern (e.g., $123.45, $1,234.56)
    PRICE_PATTERN = r"\$[\d,]+\.?\d{0,2}"
    
    # Rating pattern (e.g., 4.5 out of 5)
    RATING_PATTERN = r"[\d.]+\s*(?:out of|/)\s*5"
    
    # Product ASIN pattern (e.g., B0XXXXXXXXXX)
    ASIN_PATTERN = r"[A-Z0-9]{10}"
    
    # Amazon URL pattern
    AMAZON_URL_PATTERN = r"https?://(?:www\.)?amazon\.com.*"
