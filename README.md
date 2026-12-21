# QA Automation Framework

## Project Overview

This is a comprehensive QA automation framework for testing web applications.

**Website Under Test:** https://www.amazon.com

**Technology Stack:**
- Python 3.11+
- Playwright
- Pytest
- Page Object Model (POM)
- Allure Reports
- JSON for test data

## Quick Start

### Setup

1. Clone or navigate to the project directory
2. Create a Python virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Configure environment:
   ```bash
   cp .env.example .env
   ```

### Running Tests

- Run all tests:
  ```bash
  pytest
  ```

- Run with specific marker:
  ```bash
  pytest -m smoke
  ```

- Run specific test file:
  ```bash
  pytest tests/test_suites/test_file.py
  ```

- Run with Allure report generation:
  ```bash
  pytest --alluredir=reports/allure-results
  ```

- View Allure report:
  ```bash
  allure serve reports/allure-results/
  ```

## Project Structure

```
qa-automation/
├── config/                   # Configuration
│   ├── __init__.py
│   └── settings.py
├── documentation/            # Project documentation
│   ├── PROJECT_STATUS.md
│   ├── DECISIONS.md
│   ├── APPLICATION_ANALYSIS.md
│   ├── TEST_PLAN.md
│   ├── TEST_EXECUTION_REPORT.md
│   └── CHANGELOG.md
├── tests/                    # Test code
│   ├── pages/               # Page Object Model
│   │   ├── __init__.py
│   │   └── base_page.py
│   ├── test_suites/         # Test cases
│   │   └── __init__.py
│   ├── test_data/           # Test data
│   │   ├── __init__.py
│   │   └── test_data.json
│   ├── utils/               # Utilities
│   │   ├── __init__.py
│   │   ├── logger.py
│   │   └── helpers.py
│   ├── __init__.py
│   └── conftest.py
├── reports/                 # Test reports
│   ├── allure-results/
│   ├── allure-report/
│   ├── screenshots/
│   └── execution-logs/
├── artifacts/               # Debug artifacts
│   ├── screenshots/
│   └── playwright-traces/
├── requirements.txt
├── pytest.ini
├── .env.example
├── .gitignore
├── README.md
└── baseInstructions.md
```

## Key Features

- **Page Object Model:** Maintainable, reusable page object classes
- **Async Automation:** Modern async/await patterns with Playwright
- **Comprehensive Logging:** Detailed logging for debugging
- **Screenshot Capture:** Automatic screenshots on failure
- **Test Data Management:** Externalized test data in JSON
- **Allure Reporting:** Professional test reports
- **Configuration Management:** Environment-based configuration

## Documentation

- **baseInstructions.md** - Framework rules and workflow
- **PROJECT_STATUS.md** - Current project status and phase tracking
- **DECISIONS.md** - Architectural and design decisions
- **APPLICATION_ANALYSIS.md** - Website analysis findings
- **TEST_PLAN.md** - Detailed test planning
- **TEST_EXECUTION_REPORT.md** - Test execution results and metrics
- **CHANGELOG.md** - Project history and changes

## Development Workflow

This project follows a strict phase-by-phase workflow:

1. **Phase 0:** Project Initialization ✓
2. **Phase 1:** Website Discovery and Analysis
3. **Phase 2:** Test Planning
4. **Phase 3:** Automation Architecture and Implementation
5. **Phase 4:** Test Execution
6. **Phase 5:** Reporting and Final Review

Each phase requires explicit approval before proceeding to the next.

## Configuration

Environment variables can be set in `.env` file:

```
HEADLESS_MODE=true
BROWSER_TYPE=chromium
TIMEOUT_SECONDS=30
BASE_URL=https://www.amazon.com
LOG_LEVEL=INFO
SCREENSHOT_ON_FAILURE=true
TRACE_ENABLED=true
```

## Contributing

Follow the mandatory project structure and conventions:
- All page objects in `tests/pages/`
- All test cases in `tests/test_suites/`
- All test data in `tests/test_data/`
- Keep documentation synchronized
- Record all decisions in DECISIONS.md

## License

Internal use only.
