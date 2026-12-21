# Test Plan

**Project:** QA Automation - Amazon.com

**Status:** COMPLETE - Awaiting Approval

**Version:** 1.0

**Date:** 2024-12-21

**Last Updated:** 2024-12-21

---

## 1. Test Scope

### In Scope
- Homepage functionality and navigation
- Search functionality (basic search, autocomplete)
- Search results page (filtering, sorting, pagination)
- Product detail page (product information, specifications)
- UI element visibility and state
- Navigation consistency
- Basic data validation

### Out of Scope (Requires Authentication)
- User sign-in and account creation
- Shopping cart operations
- Checkout and payment processing
- Order history and returns management
- Wishlist operations
- Account settings and preferences
- Customer reviews submission

### Out of Scope (Cannot Test Reliably)
- Dynamic pricing and inventory (changes in real-time)
- Geolocation-based content variations
- Third-party ad network functionality
- Performance/load testing
- Accessibility (requires dedicated WCAG testing)

---

## 2. Test Strategy

### Testing Approach
- **Functional Testing:** Verify core user workflows
- **Positive Testing:** Valid inputs and successful flows
- **Negative Testing:** Invalid inputs, error handling (where possible)
- **UI Testing:** Element visibility, states, navigation consistency
- **Data Validation:** Product information accuracy

### Browser & Environment
- Primary Browser: Chromium
- Headless Mode: Can toggle via configuration
- Regional: Testing from Israel delivery location (as discovered)
- Authentication: No login tests (out of scope)

### Test Data Strategy
- Use externally searchable products (e.g., "laptop")
- Avoid region-specific or inventory-dependent products
- Use stable product selectors (/dp/ URLs)
- Mock/fixture test data where appropriate

### Automation Feasibility
- **Highly Automatable:** Search, filters, pagination, navigation
- **Moderately Automatable:** Product details, sorting
- **Not Automatable:** Authentication, payment, real-time inventory

---

## 3. Test Scenarios

### Module 1: Homepage

#### TC-HOME-001 | Homepage Load and Display
- **Priority:** P0 (Critical)
- **Type:** Functional / UI
- **Preconditions:** Browser can access www.amazon.com
- **Steps:**
  1. Navigate to https://www.amazon.com/
  2. Wait for page to load
  3. Verify header elements visible
  4. Verify search box present
  5. Verify navigation menu present
  6. Verify promotional sections displayed
- **Expected Result:** Homepage loads without errors; all key elements visible
- **Automation:** YES
- **Dependencies:** None

#### TC-HOME-002 | Navigation Links Accessibility
- **Priority:** P1 (High)
- **Type:** Functional
- **Preconditions:** Homepage is loaded
- **Steps:**
  1. Verify "All" (departments) link present
  2. Click "All" button
  3. Verify department menu appears/expands
  4. Verify multiple category options visible
- **Expected Result:** Department menu displays with clickable categories
- **Automation:** YES
- **Dependencies:** TC-HOME-001

#### TC-HOME-003 | Search Box Presence and State
- **Priority:** P1 (High)
- **Type:** UI
- **Preconditions:** Homepage is loaded
- **Steps:**
  1. Locate search input box
  2. Verify placeholder text "Search Amazon"
  3. Verify search box is enabled
  4. Verify search button/icon present
- **Expected Result:** Search box is interactive and ready for input
- **Automation:** YES
- **Dependencies:** TC-HOME-001

#### TC-HOME-004 | Delivery Location Alert Handling
- **Priority:** P2 (Medium)
- **Type:** Functional / UI
- **Preconditions:** Homepage is loaded; user in different location
- **Steps:**
  1. Verify alert message appears
  2. Verify "Dismiss" button present
  3. Verify "Change Address" button present
  4. Click "Dismiss"
  5. Verify alert closes
- **Expected Result:** Alert displays and can be dismissed
- **Automation:** YES
- **Dependencies:** TC-HOME-001

#### TC-HOME-005 | Logo/Brand Link Navigation
- **Priority:** P2 (Medium)
- **Type:** Functional
- **Preconditions:** Homepage is loaded
- **Steps:**
  1. Click Amazon logo
  2. Verify navigation to homepage
  3. Verify URL is https://www.amazon.com/
- **Expected Result:** Logo click navigates to homepage
- **Automation:** YES
- **Dependencies:** TC-HOME-001

---

### Module 2: Search Functionality

#### TC-SEARCH-001 | Basic Search with Valid Product
- **Priority:** P0 (Critical)
- **Type:** Functional
- **Preconditions:** Homepage is loaded; search box is visible
- **Test Data:** Search term: "laptop"
- **Steps:**
  1. Click search input box
  2. Type "laptop"
  3. Verify autocomplete suggestions appear
  4. Press Enter or click search button
  5. Wait for results page to load
  6. Verify URL contains search query parameter
- **Expected Result:** Search results page loads with laptop products
- **Automation:** YES
- **Dependencies:** TC-HOME-003

#### TC-SEARCH-002 | Autocomplete Suggestions Display
- **Priority:** P1 (High)
- **Type:** Functional / UI
- **Preconditions:** Homepage is loaded; search box focused
- **Test Data:** "laptop"
- **Steps:**
  1. Click search input
  2. Type "laptop"
  3. Wait 1 second for autocomplete
  4. Count suggestion items
  5. Verify suggestions are clickable
- **Expected Result:** Autocomplete dropdown shows 10+ relevant suggestions
- **Automation:** YES
- **Dependencies:** TC-HOME-003

#### TC-SEARCH-003 | Search with Empty Input
- **Priority:** P2 (Medium)
- **Type:** Negative / Error Handling
- **Preconditions:** Homepage is loaded; search box visible
- **Steps:**
  1. Click search button without entering text
  2. Observe behavior
- **Expected Result:** Page either shows all products or displays error message (behavior documented)
- **Automation:** YES
- **Dependencies:** TC-HOME-003

#### TC-SEARCH-004 | Search Special Characters
- **Priority:** P3 (Low)
- **Type:** Negative / Edge Case
- **Preconditions:** Homepage is loaded
- **Test Data:** "!@#$%^&*()"
- **Steps:**
  1. Enter special characters in search
  2. Submit search
  3. Observe results
- **Expected Result:** Search handles special characters gracefully (no crash)
- **Automation:** YES
- **Dependencies:** TC-HOME-003

---

### Module 3: Search Results Page

#### TC-RESULTS-001 | Search Results Display
- **Priority:** P0 (Critical)
- **Type:** Functional
- **Preconditions:** Successful search completed
- **Test Data:** Search: "laptop"
- **Steps:**
  1. Verify results page loads
  2. Verify product grid displays
  3. Count products on page (expect 20-30)
  4. Verify each product shows: image, title, rating, price
  5. Verify search term in page title
- **Expected Result:** Results page shows product grid with complete information
- **Automation:** YES
- **Dependencies:** TC-SEARCH-001

#### TC-RESULTS-002 | Filter Panel Presence and Functionality
- **Priority:** P1 (High)
- **Type:** Functional / UI
- **Preconditions:** Search results page loaded
- **Steps:**
  1. Verify filter panel visible (left sidebar)
  2. Verify multiple filter categories displayed
  3. Click a filter option (e.g., price range, brand)
  4. Observe product list updates
- **Expected Result:** Filters are visible and clickable; results update when filter applied
- **Automation:** YES
- **Dependencies:** TC-RESULTS-001

#### TC-RESULTS-003 | Sort Dropdown Functionality
- **Priority:** P1 (High)
- **Type:** Functional
- **Preconditions:** Search results page loaded
- **Steps:**
  1. Locate sort dropdown
  2. Click sort dropdown
  3. Verify sort options visible (relevance, price, rating, etc.)
  4. Select "Price: Low to High"
  5. Verify results reorder
- **Expected Result:** Sort dropdown changes product order correctly
- **Automation:** YES
- **Dependencies:** TC-RESULTS-001

#### TC-RESULTS-004 | Pagination Navigation
- **Priority:** P2 (Medium)
- **Type:** Functional
- **Preconditions:** Search results page loaded with multiple pages
- **Steps:**
  1. Verify pagination controls visible (if applicable)
  2. Note current page number
  3. Click next page button
  4. Verify new products display
  5. Verify URL/page number updates
- **Expected Result:** Pagination navigates to next result set
- **Automation:** YES (if pagination visible)
- **Dependencies:** TC-RESULTS-001

#### TC-RESULTS-005 | Product Card Information Accuracy
- **Priority:** P2 (Medium)
- **Type:** Data Validation
- **Preconditions:** Search results page loaded
- **Steps:**
  1. Select first product card
  2. Verify image displays
  3. Verify product title is non-empty
  4. Verify rating (star count) displays
  5. Verify price displays with currency symbol
  6. Verify "Prime" badge (if applicable)
- **Expected Result:** All product card information complete and formatted correctly
- **Automation:** YES
- **Dependencies:** TC-RESULTS-001

#### TC-RESULTS-006 | Multiple Filters Application
- **Priority:** P2 (Medium)
- **Type:** Functional
- **Preconditions:** Search results page loaded
- **Test Data:** Filters: Price range, Brand, Rating
- **Steps:**
  1. Apply filter 1 (e.g., price $100-$500)
  2. Verify results narrow
  3. Apply filter 2 (e.g., brand "Dell")
  4. Verify results narrow further
  5. Remove filter 1
  6. Verify results expand slightly
- **Expected Result:** Multiple filters combine correctly; removing filters updates results
- **Automation:** YES
- **Dependencies:** TC-RESULTS-002

---

### Module 4: Product Detail Page

#### TC-PRODUCT-001 | Product Page Load and Basic Info
- **Priority:** P0 (Critical)
- **Type:** Functional / UI
- **Preconditions:** Clicked on product from search results
- **Steps:**
  1. Wait for product detail page to load
  2. Verify product title displays
  3. Verify brand name displays
  4. Verify product images load
  5. Verify price displays
  6. Verify rating displays
- **Expected Result:** Product page loads with complete basic information
- **Automation:** YES
- **Dependencies:** TC-RESULTS-001

#### TC-PRODUCT-002 | Product Images and Gallery
- **Priority:** P1 (High)
- **Type:** Functional / UI
- **Preconditions:** Product detail page loaded
- **Steps:**
  1. Verify main product image displays
  2. Verify thumbnail images visible (left/side panel)
  3. Click different thumbnail
  4. Verify main image updates
  5. Verify image alt text present (accessibility)
- **Expected Result:** Image gallery functions; clicking thumbnails updates main image
- **Automation:** YES
- **Dependencies:** TC-PRODUCT-001

#### TC-PRODUCT-003 | Product Specifications Display
- **Priority:** P1 (High)
- **Type:** Data Display / UI
- **Preconditions:** Product detail page loaded
- **Steps:**
  1. Scroll to specifications section
  2. Verify spec table or list displays
  3. Verify each spec has label and value
  4. Verify specs are product-specific (not generic)
- **Expected Result:** Complete product specifications display in organized format
- **Automation:** YES
- **Dependencies:** TC-PRODUCT-001

#### TC-PRODUCT-004 | Product Rating and Reviews Section
- **Priority:** P2 (Medium)
- **Type:** UI / Data Display
- **Preconditions:** Product detail page loaded
- **Steps:**
  1. Locate rating section
  2. Verify star rating displays (1-5)
  3. Verify review count displays
  4. Verify "See all reviews" link present
  5. Verify reviews section heading visible
- **Expected Result:** Rating and review information clearly displayed
- **Automation:** YES
- **Dependencies:** TC-PRODUCT-001

#### TC-PRODUCT-005 | Add to Cart Button Presence
- **Priority:** P1 (High)
- **Type:** UI
- **Preconditions:** Product detail page loaded
- **Steps:**
  1. Scroll to purchase section
  2. Verify "Add to Cart" button visible
  3. Verify button is enabled
  4. Verify button text is clear
- **Expected Result:** Add to Cart button is visible and enabled
- **Automation:** YES (button presence; click tested in Phase 4)
- **Dependencies:** TC-PRODUCT-001

#### TC-PRODUCT-006 | Product Breadcrumb Navigation
- **Priority:** P2 (Medium)
- **Type:** Navigation / UI
- **Preconditions:** Product detail page loaded
- **Steps:**
  1. Locate breadcrumb navigation
  2. Verify path displays (e.g., Electronics > Computers > Laptops)
  3. Verify breadcrumb links are clickable
  4. Click a breadcrumb link
  5. Verify navigation works
- **Expected Result:** Breadcrumb shows navigation path; links are functional
- **Automation:** YES
- **Dependencies:** TC-PRODUCT-001

#### TC-PRODUCT-007 | Add to Wishlist Button (UI Only)
- **Priority:** P2 (Medium)
- **Type:** UI
- **Preconditions:** Product detail page loaded
- **Steps:**
  1. Locate "Add to Wishlist" button
  2. Verify button is visible and enabled
  3. Verify button has heart icon or similar indicator
- **Expected Result:** Wishlist button is visible (actual functionality requires auth)
- **Automation:** YES (button presence; functionality in Phase 4 with auth)
- **Dependencies:** TC-PRODUCT-001

#### TC-PRODUCT-008 | Related/Recommended Products Section
- **Priority:** P3 (Low)
- **Type:** UI / Content
- **Preconditions:** Product detail page loaded; scrolled to bottom
- **Steps:**
  1. Locate "Related Products" or "Customers Also Bought" section
  2. Verify section displays with product cards
  3. Verify products shown are relevant to current product
- **Expected Result:** Related products section displays related items
- **Automation:** YES
- **Dependencies:** TC-PRODUCT-001

---

### Module 5: Navigation and UI Consistency

#### TC-NAV-001 | Header Consistency Across Pages
- **Priority:** P2 (Medium)
- **Type:** UI / Consistency
- **Preconditions:** None
- **Steps:**
  1. Navigate to Homepage
  2. Verify header elements (logo, search, language, sign-in, cart)
  3. Navigate to Search Results
  4. Verify same header elements present
  5. Navigate to Product Detail
  6. Verify header elements still present and functional
- **Expected Result:** Header structure consistent across all pages
- **Automation:** YES
- **Dependencies:** None

#### TC-NAV-002 | Footer Consistency Across Pages
- **Priority:** P3 (Low)
- **Type:** UI / Consistency
- **Preconditions:** None
- **Steps:**
  1. Navigate to Homepage
  2. Scroll to footer
  3. Verify footer links visible
  4. Navigate to different page
  5. Verify footer present and similar structure
- **Expected Result:** Footer structure consistent
- **Automation:** YES
- **Dependencies:** None

#### TC-NAV-003 | Back Button Functionality
- **Priority:** P2 (Medium)
- **Type:** Navigation
- **Preconditions:** Navigated through multiple pages
- **Steps:**
  1. Start at Homepage
  2. Navigate to Search Results
  3. Navigate to Product Detail
  4. Click browser back button
  5. Verify navigated to Search Results
  6. Click back again
  7. Verify navigated to Homepage
- **Expected Result:** Browser back button navigates through history correctly
- **Automation:** YES
- **Dependencies:** TC-HOME-001, TC-RESULTS-001, TC-PRODUCT-001

---

## 4. Test Data Requirements

### Search Terms
- Primary: "laptop" (reliable, diverse results)
- Secondary: "headphones", "phone", "book" (various categories)
- Edge cases: "", special characters, very long strings

### Product URLs
- Use stable /dp/ URLs from search results
- Avoid region-specific or limited-time products
- Document selected product ASINs for reproducibility

### Expected Ranges
- Search results: 20-30 products per page
- Autocomplete suggestions: 10+ items
- Product ratings: 0-5 stars
- Product prices: Varies by product

### Mock Data (If Needed)
- Test product specifications (for comparison)
- Expected filter categories
- Standard Amazon response structures

---

## 5. Test Case Summary

| Module | Test Cases | P0 | P1 | P2 | P3 |
|--------|-----------|----|----|----|----|
| **Homepage** | 5 | 1 | 2 | 2 | 0 |
| **Search** | 4 | 1 | 1 | 1 | 1 |
| **Results** | 6 | 1 | 2 | 2 | 1 |
| **Product Detail** | 8 | 1 | 3 | 2 | 2 |
| **Navigation** | 3 | 0 | 1 | 1 | 1 |
| **TOTAL** | **26** | **4** | **9** | **8** | **5** |

### Priority Distribution
- **P0 (Critical):** 4 test cases - Core functionality that must work
- **P1 (High):** 9 test cases - Important workflows users depend on
- **P2 (Medium):** 8 test cases - Secondary features and consistency
- **P3 (Low):** 5 test cases - Polish, edge cases, nice-to-have

---

## 6. Test Automation Considerations

### Highly Automatable (Will Implement)
- Search functionality
- Results filtering and sorting
- Product navigation
- UI element visibility
- Navigation consistency
- Data validation

### Requires Manual Testing or Special Handling
- Responsive design across devices
- Regional content variations
- Real-time inventory changes
- Dynamic pricing

### Not Automatable (Out of Scope)
- Authentication flows
- Payment processing
- Shopping cart operations
- Real-time performance
- Third-party integrations

---

## 7. Risks and Dependencies

### Risks
| Risk | Impact | Mitigation |
|------|--------|-----------|
| Product availability changes | Medium | Use stable search terms that have consistent results |
| Pricing changes | Low | Don't assert exact prices; verify price format only |
| Regional content blocking | Medium | Use verified location; test with /ref parameters |
| Dynamic page elements | Medium | Use explicit waits; stable selectors with data attributes |
| Third-party script failures | Low | Core functionality works despite ad/tracking failures |

### Dependencies
- All Homepage tests must pass before Search tests
- Search tests must pass before Results tests
- Results tests must pass before Product tests
- Product tests must pass before Navigation tests

---

## 8. Automation Feasibility Assessment

### Automation Difficulty Levels

**Easy (Automate First Phase):**
- TC-HOME-001, TC-HOME-003, TC-HOME-004
- TC-SEARCH-001, TC-SEARCH-002
- TC-RESULTS-001, TC-RESULTS-002

**Medium (Automate Phase 2):**
- TC-HOME-002, TC-HOME-005
- TC-RESULTS-003, TC-RESULTS-005
- TC-PRODUCT-001, TC-PRODUCT-002, TC-PRODUCT-003

**Complex (Automate Phase 3):**
- TC-RESULTS-004, TC-RESULTS-006
- TC-PRODUCT-004 through TC-PRODUCT-008
- TC-NAV-001, TC-NAV-002, TC-NAV-003

---

## 9. Open Questions and Gaps

1. **Authentication:** Should we implement sign-in tests with test credentials? (Currently out of scope)
2. **Regional Variations:** How to handle different regional content in CI/CD?
3. **Dynamic Content:** How to handle products that change/disappear?
4. **Price Verification:** Should prices be exact or just format validation?
5. **Performance Baselines:** Should we establish page load time baselines?
6. **Mobile Testing:** Should we test mobile responsive layouts?

---

## 10. Next Steps

This Test Plan defines **26 comprehensive test cases** across 5 modules covering critical and high-priority functionality of Amazon.com that can be reliably automated without authentication.

The test cases are:
- ✅ Traceable to discovered features (from APPLICATION_ANALYSIS.md)
- ✅ Prioritized by business criticality
- ✅ Formatted according to framework standards
- ✅ Grouped by functional modules
- ✅ Identified for automation feasibility

**Ready for Phase 3: Automation Implementation**

