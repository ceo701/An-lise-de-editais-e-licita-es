# Test Coverage Analysis

## Current State

| Metric | Value |
|---|---|
| Source files | 0 |
| Test files | 0 |
| Test configuration | None |
| CI/CD pipeline | None |
| Test coverage | N/A |

The repository currently contains only a `README.md`. No source code or test infrastructure exists yet.

---

## Proposed Architecture & Test Strategy

Based on the project description (AI-powered analysis of public bidding notices / "editais e licitacoes"), below is a recommended module structure and the tests each module needs.

### 1. Data Ingestion Module
**Purpose:** Fetch and parse public bidding notices from government portals.

**Needs tests for:**
- Parsing HTML/PDF documents from bidding portals
- Handling malformed or incomplete documents
- Rate limiting and retry logic for HTTP requests
- Data validation of extracted fields (dates, values, IDs)

### 2. Data Models / Storage
**Purpose:** Store and manage bidding data (notices, analysis results, financial projections).

**Needs tests for:**
- Schema validation (required fields, types, constraints)
- CRUD operations
- Database migrations
- Data serialization/deserialization

### 3. AI Analysis Engine
**Purpose:** Use AI to analyze bidding variables, profitability, and risk.

**Needs tests for:**
- Prompt construction and formatting
- Response parsing from AI models
- Handling of API errors and rate limits
- Analysis output validation (expected structure, value ranges)
- Edge cases: empty input, very large documents, non-Portuguese text

### 4. Financial / Profitability Calculator
**Purpose:** Calculate whether a bidding opportunity is profitable.

**Needs tests for:**
- Cost calculations with known inputs (unit tests)
- Margin and profitability thresholds
- Currency formatting and rounding
- Boundary conditions (zero values, negative margins)

### 5. API Layer (if applicable)
**Purpose:** Expose analysis results via REST/GraphQL API.

**Needs tests for:**
- Endpoint request/response contracts
- Authentication and authorization
- Input validation and error responses
- Pagination and filtering

### 6. Integration Tests
- End-to-end flow: ingest a notice -> analyze -> produce profitability report
- External service mocking (government portals, AI APIs)

---

## Recommended Test Infrastructure

| Tool | Purpose |
|---|---|
| `pytest` | Test runner and framework |
| `pytest-cov` | Coverage reporting |
| `pytest-asyncio` | Async test support (for HTTP clients) |
| `unittest.mock` / `responses` | Mocking HTTP calls and external services |
| GitHub Actions | CI pipeline to run tests on every push/PR |

### Suggested `pytest.ini` starter:
```ini
[pytest]
testpaths = tests
python_files = test_*.py
python_functions = test_*
addopts = --cov=src --cov-report=term-missing --strict-markers
```

### Suggested directory structure:
```
src/
  ingestion/
  models/
  analysis/
  finance/
  api/
tests/
  test_ingestion/
  test_models/
  test_analysis/
  test_finance/
  test_api/
  conftest.py        # shared fixtures
```

---

## Priority Recommendations

| Priority | Area | Reason |
|---|---|---|
| **P0** | Set up test infrastructure (pytest, CI) | Foundation for everything else |
| **P0** | Data models + validation tests | Prevents bad data from propagating |
| **P1** | Financial calculator unit tests | Core business logic, must be correct |
| **P1** | AI response parsing tests | Brittle integration point, needs guardrails |
| **P2** | Ingestion parsing tests | Government portals change format often |
| **P2** | Integration / end-to-end tests | Validates the full pipeline works |
