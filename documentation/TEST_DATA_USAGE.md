# Test Data Usage Guide

## Where Test Data is Read

The test data file at `/tests/test_data/test_data.json` is read using the **TestDataLoader** utility class located in:

**File:** `/tests/utils/helpers.py`

---

## Code Location and Implementation

### Primary Method: `load_test_data()`

```python
# Location: tests/utils/helpers.py (Lines 5-19)

class TestDataLoader:
    """Utility class to load and manage test data from JSON files."""
    
    @staticmethod
    def load_test_data(filename: str = "test_data.json") -> dict:
        """Load test data from a JSON file."""
        filepath = Path(__file__).parent.parent / "test_data" / filename
        try:
            with open(filepath, 'r') as f:
                data = json.load(f)
            logger.info(f"Test data loaded from: {filepath}")
            return data
        except FileNotFoundError:
            logger.error(f"Test data file not found: {filepath}")
            return {}
        except json.JSONDecodeError as e:
            logger.error(f"Error decoding JSON from {filepath}: {e}")
            return {}
```

**How it works:**
1. **Path Resolution:** `Path(__file__).parent.parent / "test_data" / filename`
   - `__file__` = `/tests/utils/helpers.py`
   - `.parent` = `/tests/utils/`
   - `.parent` (again) = `/tests/`
   - `/ "test_data" / filename` = `/tests/test_data/test_data.json`

2. **File Loading:** Opens the JSON file and parses it into a Python dictionary

3. **Error Handling:**
   - Logs error if file not found
   - Logs error if JSON is malformed
   - Returns empty dict on error (graceful degradation)

---

## How to Use in Test Cases

### RECOMMENDED: Using Constants Class

In your test files, use the **TestData** class from `tests/test_data/constants.py`:

```python
# Location: tests/test_data/constants.py

from tests.test_data.constants import TestData

class TestData:
    """Test data constants."""
    
    # Search terms
    SEARCH_TERM_LAPTOP = "laptop"
    SEARCH_TERM_HEADPHONES = "headphones"
    SEARCH_TERM_BOOK = "book"
    SEARCH_TERM_INVALID = "xyzabc123notareal"
    # ... more constants
```

**Usage in tests:**
```python
@pytest.mark.asyncio
async def test_basic_search_functionality(home_page, search_page):
    test_data = TestData()
    search_term = test_data.SEARCH_TERM_LAPTOP  # Direct access to constant
    await search_page.search_for_term(search_term)
```

---

## Examples from Phase 3

### Example 1: Search Test (test_search.py)

**Location:** `tests/test_suites/test_search.py` Line 32

```python
from tests.test_data.constants import TestData

@pytest.mark.asyncio
async def test_basic_search_functionality(home_page, search_page):
    test_data = TestData()
    
    # Navigate to homepage
    await home_page.navigate_to_home()
    
    # Perform search using test data constant
    search_term = test_data.SEARCH_TERM_LAPTOP  # From constants.py
    await search_page.search_for_term(search_term)
```

### Example 2: Product Detail Test (test_product_detail.py)

**Location:** `tests/test_suites/test_product_detail.py` Line 50

```python
from tests.test_data.constants import TestData

@pytest.mark.asyncio
async def test_product_detail_page_loads(home_page, search_page, search_results_page, product_detail_page):
    test_data = TestData()
    
    # Navigate and search using test data
    await home_page.navigate_to_home()
    await search_page.search_for_term(test_data.SEARCH_TERM_LAPTOP)
    
    # Click first result
    await search_results_page.click_first_result()
    
    # Verify product page loaded
    page_loaded = await product_detail_page.verify_product_page_loaded()
    assert page_loaded
```

---

## Test Data File Structure

**File Location:** `/tests/test_data/test_data.json`

```json
{
  "search_terms": {
    "valid_single_keyword": "laptop",
    "valid_multiple_keywords": "gaming laptop",
    "valid_product_specific": "headphones",
    "valid_book_search": "book",
    "invalid_search": "xyzabc123notarealproduct",
    "special_characters_search": "@#$%^&*()"
  },
  "products": {
    "search_laptop": {
      "search_term": "laptop",
      "expected_product_type": "electronics",
      "min_expected_results": 1000,
      "typical_price_range": "$200-$2000"
    }
  },
  "filters": {
    "price_min": 100,
    "price_max": 500,
    "min_rating": 4,
    "rating_filter_text": "4 Stars & Up"
  },
  "pagination": {
    "items_per_page": 48,
    "max_pages_to_test": 5
  },
  "metadata": {
    "created_at": "2024-12-21",
    "version": "2.0",
    "description": "Test data for QA automation - Amazon.com"
  }
}
```

---

## Important Notes

1. **Path Resolution:** TestDataLoader uses relative path resolution from the helpers.py file location
2. **Error Handling:** Returns empty dict on errors (graceful degradation)
3. **Logging:** All access is logged for debugging
4. **Constants vs JSON:**
   - Use `TestData` constants for static data
   - Use JSON file for dynamic data that testers update

