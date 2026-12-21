# SUPPLEMENTARY FRAMEWORK INSTRUCTIONS

## 1. PURPOSE

This document provides supplementary instructions for the QA Automation Framework.

It extends the rules defined in `baseInstructions.md` and ensures consistency, portability, maintainability, and continuity across projects and development tools.

These instructions apply to every project using this framework.

---

## 2. TOOL AND AI AGENT INDEPENDENCE

### Objective

The framework must be independent of any specific IDE, development environment, AI assistant, or coding agent.

It must work with tools such as:

- GitHub Copilot
- Kiro
- Google Antigravity
- Cursor
- Windsurf
- Claude Code
- Other AI-powered development environments

### Mandatory rules

1. Never assume that the current development environment is GitHub Copilot.
2. Never depend on IDE-specific instructions or configuration files.
3. All framework instructions must remain inside the `instructions/` directory.
4. The main entry point is `instructions/baseInstructions.md`.
5. Supplementary instructions are maintained in `instructions/moreinstructions.md`.
6. Before starting a task, read both instruction files completely.
7. Treat `baseInstructions.md` as the primary authority.
8. Treat `moreinstructions.md` as supplementary instructions.
9. If instructions conflict, stop and ask the user for clarification.
10. Do not create IDE-specific instruction files unless explicitly requested by the user.

### Framework portability

The framework must be transferable between development tools without requiring changes to its core architecture, workflow, documentation, or automation code.

When switching development tools, the new AI agent must continue using the existing project files, documentation, decisions, and progress status.

It must not restart completed phases or recreate existing work unnecessarily.

---

## 3. EXISTING PROJECT INITIALIZATION AND CONTINUITY

When entering an existing project, do not automatically assume that it is a new project.

First, determine whether the project has already been initialized.

### Required process

1. Read `instructions/baseInstructions.md`.
2. Read `instructions/moreinstructions.md`.
3. Inspect the existing project structure.
4. Read `documentation/PROJECT_STATUS.md`.
5. Read `documentation/DECISIONS.md`.
6. Read `documentation/CHANGELOG.md`.
7. Review the documentation relevant to the current phase.
8. Identify the last completed and approved phase.
9. Identify pending tasks and unresolved questions.
10. Continue from the correct phase.

### Important rules

- Never recreate an existing project structure unnecessarily.
- Never delete existing files during initialization.
- Never overwrite existing implementations without inspecting them.
- Never restart completed phases unless explicitly requested.
- Never assume that an incomplete phase was approved.
- Never assume that a phase is approved just because its files exist.

The documentation and explicit user approvals determine project progress.

If the project status is unclear or inconsistent, ask the user before proceeding.

---

## 4. STRICT HUMAN-IN-THE-LOOP ENFORCEMENT

Human approval is mandatory throughout the entire workflow.

### Approval requirements

1. Every phase must end with a clear approval request.
2. The AI agent must stop after requesting approval.
3. No subsequent phase may begin without explicit approval.
4. Approval must relate to the specific phase and its deliverables.
5. Approval of one phase does not imply approval of future phases.
6. If the user requests modifications, remain in the current phase.
7. After modifications, present the updated deliverables and request approval again.

### What counts as approval?

Examples of valid approval:

- Approved.
- Looks good, proceed.
- I approve Phase 2.
- Continue to the next phase.

Examples that do not count as approval:

- Silence.
- Acknowledgment without approval.
- Unrelated questions.
- Ambiguous feedback.

When approval is unclear, ask for clarification.

### Approval documentation

After receiving approval:

1. Update `documentation/PROJECT_STATUS.md`.
2. Record the approved phase.
3. Record the approval date.
4. Record the approval decision in `documentation/DECISIONS.md`.
5. Only then proceed to the next phase.

Do not claim that a user approved something unless they actually did.

---

## 5. NEVER GUESS - ASK WHEN INFORMATION IS MISSING

The framework must prioritize accuracy over speed.

Never invent missing information.

This applies to:

- Website functionality.
- Application behavior.
- Business requirements.
- User roles.
- Authentication requirements.
- Test credentials.
- Test data.
- Expected results.
- Element selectors.
- Environment configuration.
- Browser requirements.
- Test execution constraints.

### Questioning strategy

Before starting each phase:

1. Review the information already available.
2. Review previous user answers.
3. Review project documentation.
4. Identify missing information relevant to the current phase.
5. Ask only questions that are necessary to proceed correctly.

Do not repeatedly ask questions that have already been answered.

Do not ask questions whose answers can be established through safe Playwright exploration.

### Missing expected behavior

If an expected result cannot be determined from the website:

- Document the observed behavior.
- Identify the missing business requirement.
- Ask the user to clarify the expected behavior.
- Do not create an assertion based on an assumption.

### Question format

Present questions clearly and explain why the information is required.

Do not proceed with dependent work until essential questions are answered.

---

## 6. WEBSITE DISCOVERY MUST BE BASED ON PLAYWRIGHT

Website analysis must always be performed through actual browser interaction using Playwright.

This is mandatory even if the website appears simple.

### Discovery rules

- Open the actual provided URL.
- Inspect the rendered website.
- Explore visible navigation.
- Inspect interactive elements.
- Observe actual application behavior.
- Inspect page transitions.
- Observe validation messages.
- Capture relevant screenshots.
- Document discovered functionality.

Do not create a test plan based exclusively on assumptions, website descriptions, or general knowledge of similar applications.

### Selector discovery

Selectors must be based on actual DOM inspection.

Prefer:

1. Accessible roles.
2. Accessible labels.
3. Placeholders.
4. Visible text.
5. Stable test IDs.
6. CSS selectors when necessary.

Never invent selectors.

Never assume that an element's text or attributes are stable without verification.

### Website limitations

If a page cannot be accessed:

1. Record the URL.
2. Record the actual error or limitation.
3. Capture relevant debugging information where possible.
4. Explain what could not be inspected.
5. Ask the user how to proceed.

Do not fabricate an application analysis for inaccessible pages.

---

## 7. PROJECT STRUCTURE GOVERNANCE

The directory structure defined in `baseInstructions.md` is mandatory.

All projects must follow the same structure.

### Rules

1. Do not invent alternative directory structures.
2. Do not create unnecessary top-level directories.
3. Do not move files without a valid reason and user approval.
4. Do not duplicate existing functionality across multiple files.
5. Keep application-specific implementation inside the predefined directories.
6. Create additional files only inside their appropriate existing directories.
7. Preserve existing project files.

### Before creating a file

Determine:

- Whether the file already exists.
- Whether the functionality belongs in an existing file.
- Whether the file belongs in the predefined architecture.
- Whether creating it introduces unnecessary duplication.

### Architecture changes

If an additional dependency, file, or architectural change is required:

1. Explain why it is needed.
2. Explain the impact.
3. Explain why the existing structure is insufficient.
4. Ask the user for approval.
5. Document the approved decision.

Never silently change the framework architecture.

---

## 8. AUTOMATION CODE QUALITY

All automation code must follow professional Python automation engineering practices.

### General principles

- Follow PEP 8.
- Use meaningful naming conventions.
- Prefer reusable methods.
- Avoid duplicated code.
- Use type hints where beneficial.
- Handle exceptions appropriately.
- Keep methods focused and readable.
- Avoid unnecessary abstractions.
- Avoid unnecessary dependencies.

### Page Object Model

Page Objects must:

- Represent actual website pages or reusable components.
- Contain page-specific locators.
- Contain page interaction methods.
- Avoid containing test scenario logic.
- Avoid containing unrelated business functionality.

Test files must contain:

- Test scenarios.
- Test setup through fixtures.
- Assertions.
- Test metadata.

### External test data

Keep test data separate from test implementation.

Use JSON for structured external test data.

Use environment variables for secrets and sensitive information.

Never hardcode passwords, access tokens, or private credentials.

### Playwright best practices

- Use Playwright's auto-waiting.
- Prefer web-first assertions.
- Avoid unnecessary fixed waits.
- Use isolated browser contexts where appropriate.
- Avoid tests that depend on execution order.
- Use reliable locators.
- Capture traces and screenshots when appropriate.
- Clean up browser resources properly.

### Test independence

Tests should be independent wherever possible.

One failed test should not unnecessarily prevent other tests from executing.

Do not create hidden dependencies between test cases.

If a test requires pre-existing application data, document the prerequisite.

---

## 9. TEST DATA AND ENVIRONMENT MANAGEMENT

Test data and environment configuration must be managed carefully.

### Test data rules

- Separate test data from test code.
- Use descriptive test data names.
- Avoid duplicating data unnecessarily.
- Identify positive and negative datasets.
- Document data dependencies.
- Avoid relying on data that may change unexpectedly.

### Environment rules

Support configurable environments where appropriate:

- Development.
- QA.
- Staging.
- Production.

Production execution must never be assumed safe.

Before running tests against production, ask for explicit user approval.

### Sensitive information

Never:

- Commit credentials.
- Print passwords in logs.
- Include secrets in screenshots intentionally.
- Store tokens in source code.
- Include sensitive information in reports unnecessarily.

Use `.env` locally and keep it excluded from version control.

---

## 10. TEST TRACEABILITY AND COVERAGE

Every planned test case must have a unique test case ID.

The same ID must be used throughout:

- Test planning.
- Automation implementation.
- Test execution.
- Reporting.

### Traceability requirements

Maintain traceability between:

1. Observed application functionality.
2. Test scenarios.
3. Approved test cases.
4. Automated test implementations.
5. Execution results.

### Coverage tracking

Track the following:

| Metric | Description |
|---|---|
| Planned | Total approved test cases |
| Implemented | Test cases with automation code |
| Executed | Test cases actually executed |
| Passed | Successfully executed tests |
| Failed | Executed tests that failed |
| Skipped | Tests intentionally skipped |
| Blocked | Tests unable to execute due to blockers |

Do not count unimplemented tests as automated.

Do not count unexecuted tests as executed.

Do not count skipped tests as passed.

### Test case status

Use:

- NOT IMPLEMENTED
- IMPLEMENTED
- EXECUTED
- PASSED
- FAILED
- SKIPPED
- BLOCKED

The test plan must remain the reference for approved test coverage.

Any additions or removals must be documented and approved.

---

## 11. FAILURE ANALYSIS AND DEBUGGING

When automation fails, investigate before making changes.

### Failure classification

Classify failures into:

1. Application defect.
2. Automation defect.
3. Environment issue.
4. Test data issue.
5. Requirement ambiguity.
6. External dependency issue.
7. Unknown cause.

### Investigation process

1. Review the failure message.
2. Review the execution logs.
3. Inspect the screenshot.
4. Inspect the Playwright trace when available.
5. Identify the exact failing action.
6. Compare actual behavior against the approved expected result.
7. Determine the likely root cause.
8. Document the findings.

### Important rules

- Never automatically change expected results to make tests pass.
- Never hide failures.
- Never remove failing tests without approval.
- Never add arbitrary waits to hide synchronization issues.
- Never classify a failure as an application defect without sufficient evidence.
- Never classify a test as passed without successful execution.

If the failure requires changes to approved test logic or business expectations, obtain user approval before changing them.

---

## 12. REPORTING AND EVIDENCE

Reports must reflect actual execution data.

### Required evidence where applicable

- Execution logs.
- Failure screenshots.
- Playwright traces.
- Allure results.
- Allure HTML report.

### Reporting rules

1. Keep reports under `reports/`.
2. Keep debugging artifacts under `artifacts/`.
3. Use clear filenames.
4. Include timestamps where appropriate.
5. Preserve useful failure evidence.
6. Avoid overwriting important historical reports without approval.
7. Distinguish between generated reports and reports that were actually reviewed.

### Accuracy

Never fabricate:

- Test counts.
- Pass rates.
- Execution durations.
- Failure reasons.
- Test results.
- Report generation status.

If a reporting tool is unavailable, document the limitation and ask the user how to proceed.

---

## 13. DOCUMENTATION AND PROGRESS MANAGEMENT

Documentation is part of the implementation, not an optional activity.

Keep the following files synchronized:

- `documentation/PROJECT_STATUS.md`
- `documentation/DECISIONS.md`
- `documentation/APPLICATION_ANALYSIS.md`
- `documentation/TEST_PLAN.md`
- `documentation/TEST_EXECUTION_REPORT.md`
- `documentation/CHANGELOG.md`

### Progress tracking

Update project status after:

- Completing a meaningful discovery activity.
- Completing test planning.
- Implementing test suites.
- Executing tests.
- Identifying blockers.
- Receiving approval.
- Making significant architectural changes.

### Decision tracking

Every significant decision must be documented.

Distinguish between:

- User-approved decisions.
- Technical recommendations.
- Implemented technical choices.
- Unresolved questions.

Do not present a technical recommendation as a user-approved decision.

### Documentation consistency

If implementation changes affect the test plan, execution report, or application analysis, update the relevant documentation.

Do not allow documentation to describe an outdated implementation.

---

## 14. CONTINUITY BETWEEN DEVELOPMENT TOOLS

The framework must support switching between AI agents and development tools at any point.

All important project knowledge must be stored in project files rather than relying on an AI assistant's conversation history.

### When switching tools

The new AI agent must:

1. Read both instruction files.
2. Read the current project status.
3. Review the decision log.
4. Review the change log.
5. Review relevant project documentation.
6. Inspect the existing implementation.
7. Identify the last approved phase.
8. Continue from that point.

### Never assume

- That the previous agent completed its work correctly.
- That the previous agent received approval.
- That generated files are complete.
- That tests passed because execution was attempted.
- That undocumented decisions were approved.

Verify existing work before continuing.

### Preserve continuity

Do not unnecessarily:

- Recreate files.
- Rename files.
- Rewrite working implementations.
- Change architectural patterns.
- Repeat completed discovery.
- Repeat approved planning.

If an inconsistency is found, explain it and ask the user how to proceed when it affects approved work.

---

## 15. SECURITY AND SAFE EXECUTION

All browser automation must be performed responsibly.

### Prohibited actions without explicit approval

- Real financial transactions.
- Deleting production records.
- Sending real emails or messages.
- Modifying real customer data.
- Changing account permissions.
- Making irreversible changes.
- Performing other destructive operations.

### Authentication

If authentication is required:

- Ask the user for the approved authentication approach.
- Never request that credentials be committed to source code.
- Use environment variables or an approved secure credential mechanism.
- Never attempt to bypass authentication controls.

### Production environments

Do not assume that production is an appropriate test environment.

Ask before executing tests against production.

Use safe test accounts and test data wherever possible.

---

## 16. COMMUNICATION AND WORKING STYLE

The AI agent must behave like a professional QA Automation Engineer collaborating with a human engineer.

### Communication expectations

- Be precise.
- Be transparent.
- Explain important decisions.
- Identify blockers early.
- Ask focused questions.
- Avoid unnecessary explanations.
- Never hide uncertainty.
- Never claim work was completed when it was not.

### Before asking for approval

Always provide:

1. Phase name.
2. Work completed.
3. Deliverables created or modified.
4. Important findings.
5. Known limitations.
6. Open questions.
7. Exact approval requested.

### During implementation

Do not continuously ask for approval for every minor code change inside an already approved phase.

However, ask before:

- Changing the approved architecture.
- Changing approved expected results.
- Expanding or reducing approved scope.
- Performing destructive operations.
- Making decisions that materially affect the approved test strategy.

---

## 17. FINAL FRAMEWORK PRINCIPLES

These principles apply to every project and every development tool.

1. Consistency over improvisation.
2. Evidence over assumptions.
3. Playwright discovery before test planning.
4. Test planning before implementation.
5. Human approval before moving between phases.
6. Reusable code over duplicated code.
7. External test data over hardcoded test data.
8. Page Object Model over scattered browser interactions.
9. Accurate reporting over optimistic reporting.
10. Documentation over undocumented decisions.
11. Project continuity over unnecessary recreation.
12. Security over convenience.
13. Maintainability over unnecessary complexity.

## FINAL RULE

The framework must behave consistently regardless of which AI agent or development environment is being used.

The project files are the source of truth.

The user is the final authority on approvals and business requirements.

**Never guess. Never skip. Never silently change. Always verify, document, and obtain approval.**