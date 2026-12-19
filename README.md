# API Sentinel

**API Testing & Automated Failure Detection Suite**

A learning-focused, end-to-end QA automation project that validates a controlled REST API using Python and Postman, captures failed tests for human review, and runs regression checks in GitHub Actions.

## Why this project?

Manually checking API responses after every code change is repetitive. API Sentinel demonstrates a repeatable workflow: define expected behavior, execute HTTP requests, compare responses, report failures, and run checks automatically on repository changes.

## Features

- FastAPI demo server with health, user retrieval, user creation and demo login routes.
- Six Python API tests using Requests and Pytest.
- Six Postman requests with eleven assertions, runnable via Newman.
- Positive and negative tests for valid and invalid users and login credentials.
- Automatic Pytest failure capture in JSON with a generated ID and review status.
- Structured expected/actual status and endpoint metadata for the instrumented user-detail test.
- Rule-based severity suggestions for human review.
- Local SQLite storage of execution summaries and failure records.
- Separate Pytest and Newman HTML reports.
- GitHub Actions CI workflow for running automated tests on a hosted runner and collecting reports.

## Architecture

```mermaid
flowchart TD
    A[FastAPI demo API running with Uvicorn]
    B[Python Requests and Pytest] -->|HTTP requests| A
    C[Postman collection and Newman] -->|HTTP requests| A
    B --> D[Pytest failure hook]
    D --> E[JSON failure report]
    D --> F[SQLite test history]
    B --> G[Pytest HTML report]
    C --> H[Newman HTML report]
    I[GitHub Actions] --> B
    I --> C
    G --> J[CI report artifacts]
    H --> J
```

## Technology stack

| Tool | Role |
| --- | --- |
| Python | API and test code |
| FastAPI / Uvicorn | Demo REST API and local HTTP server |
| Requests / Pytest | HTTP client and automated assertions |
| Postman / Newman | Collection-based testing and CLI execution |
| pytest-html / htmlextra | Test report generation |
| SQLite | Local execution history and failure storage |
| Git / GitHub / GitHub Actions | Version control, code hosting and CI |

## Repository layout

```text
API-Sentinel/
├── .github/workflows/api-tests.yml
├── app/
│   ├── main.py
│   └── database.py
├── tests/
│   ├── conftest.py
│   ├── test_auth.py
│   └── test_users.py
├── postman/API-Sentinel-Collection.json
├── requirements.txt
├── package.json
├── package-lock.json
├── .gitignore
└── README.md
```

The `reports/` directory is generated locally by the test runs. Generated output, virtual environments and local databases should not be committed.

## Getting started (Windows PowerShell)

Prerequisites: Python 3.13 (the version used during development), Node.js with npm, and Git. Postman is optional if you only want to run the exported collection.

```powershell
git clone https://github.com/Vidhya307/API-Sentinel.git
cd API-Sentinel
python -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

**Terminal 1: start the demo API**

```powershell
python -m uvicorn app.main:app --reload
```

Open the API documentation at http://127.0.0.1:8000/docs. Keep this terminal running.

**Terminal 2: run Python tests**

Open a second terminal in the project directory.

```powershell
.\venv\Scripts\Activate.ps1
python -m pytest -v
python -m pytest -v --html=reports/pytest-report.html --self-contained-html
```

**Run the Postman collection**

```powershell
npm install -g newman newman-reporter-htmlextra
newman run postman/API-Sentinel-Collection.json
newman run postman/API-Sentinel-Collection.json -r cli,htmlextra --reporter-htmlextra-export reports/newman-report.html
```

Open the HTML reports in a browser.

## Test coverage

| Scenario | Expected HTTP status | Python | Postman |
| --- | ---: | --- | --- |
| Health check | 200 | — | Yes |
| Get all users | 200 | Yes | Yes |
| Get existing user | 200 | Yes | Yes |
| Get missing user | 404 | Yes | Yes |
| Create user | 201 | Yes | — |
| Login with valid demo credentials | 200 | Yes | Yes |
| Login with invalid credentials | 401 | Yes | Yes |

The 401 and 404 responses are intentional negative-test outcomes, not test failures.

## Development test results

- Python: 6 of 6 tests passed in a recorded local run (1.86 seconds).
- Newman: 6 requests and 11 of 11 assertions passed in a recorded local run (3.6 seconds).
- These are observed development results, not a performance benchmark or a promise that every future run will pass.

## Failure reports and CI

`reports/bug_reports.json` contains failures from the latest Python test run. If no captured tests fail, the report is an empty array. `reports/api_sentinel.db` retains local execution summaries and failure records.

A failed assertion is a candidate issue, not automatically a confirmed API defect. The report may also reflect incorrect test expectations or an unavailable server.

The workflow in `.github/workflows/api-tests.yml` starts the demo API in a GitHub-hosted environment, runs the two test suites and uploads report artifacts. Check the [Actions tab](https://github.com/Vidhya307/API-Sentinel/actions) to see actual workflow results.

## Limitations and next steps

- The demo API uses in-memory users and hardcoded demonstration credentials, not production-grade authentication.
- Structured HTTP metadata is currently attached to the instrumented test; expand it to every test and add request timeouts.
- The initial SQLite summary assumes all collected tests either pass or fail in the test-call stage. Add separate handling for skipped, setup-error and interrupted runs.
- SQLite is local to the machine or CI run; reports can be archived, but CI does not persist a shared database across runners.
- Future enhancements: request schema validation, isolated test data, update/delete scenarios, performance thresholds, and a dashboard for reviewing failure records.

## Author

Vidhya Devi S.  
B.Tech Information Technology  
Built as a hands-on QA, software development and automation learning project.
