# Copilot Instructions for QA Automation

## Project Context

This is a QA automation project using the following technology stack:
- **Language:** Python 3.11+
- **Testing Framework:** Pytest
- **Browser Automation:** Playwright
- **Architecture:** Page Object Model (POM)
- **Reporting:** Allure Reports
- **Test Data:** JSON
- **Logging:** Python logging

## Key Principles

1. Never guess website functionality or selectors
2. Always inspect the actual website using Playwright
3. Never create tests based on assumptions
4. Follow the mandatory project structure
5. Use the Page Object Model pattern for maintainability
6. Keep test data separate from automation code
7. Document all decisions in DECISIONS.md
8. Update PROJECT_STATUS.md regularly
9. Maintain comprehensive test execution reports

## Project Workflow

The project follows a strict phase-by-phase workflow:

1. **Phase 0:** Project Initialization ✓
2. **Phase 1:** Website Discovery and Analysis
3. **Phase 2:** Test Planning
4. **Phase 3:** Automation Architecture and Implementation
5. **Phase 4:** Test Execution
6. **Phase 5:** Reporting and Final Review

Each phase requires explicit user approval before proceeding.

## Directory Structure

```
qa-automation/
├── config/              # Configuration files
├── documentation/       # Project documentation
├── tests/              # Test code
│   ├── pages/         # Page Object Model classes
│   ├── test_suites/   # Test case implementations
│   ├── test_data/     # External test data
│   └── utils/         # Reusable utilities
├── reports/           # Test execution reports
├── artifacts/         # Debugging artifacts
└── requirements.txt   # Python dependencies
```

## Workflow Commands

- Run all tests: `pytest`
- Run specific test: `pytest tests/test_suites/test_file.py::test_name`
- Generate Allure report: `allure serve reports/allure-results/`
- Run with specific markers: `pytest -m smoke`

## Notes

- Always wait for explicit user approval before moving to the next phase
- Never skip phases
- Keep documentation synchronized with implementation
- Record all architectural and design decisions
