# APITestingFramework

## Overview

This repository implements a Python-based API test automation framework for a loan default prediction service. It uses `pytest` as the test runner and `playwright` request context for HTTP API calls. The suite includes functional tests, classification checks, invalid payload validations, and data-driven tests using CSV test data.

## Framework Type: Hybrid

- API automation testing framework
- Pytest-based test runner
- Playwright HTTP request context for API interaction
- Data-driven tests using CSV input files
- Modular structure with reusable helpers and fixtures

## Repository Structure

- `tests/` - test cases grouped by purpose
  - `test_Functional.py` - valid input and endpoint behavior tests
  - `test_ClassificationChecks.py` - prediction classification scenarios
  - `test_PayloadValidations.py` - invalid payload and validation tests
- `utils/` - reusable support code
  - `api_helper.py` - HTTP request wrapper using Playwright
  - `csv_reader.py` - CSV data loader for parameterized tests
- `test_data/` - test payload datasets
  - `payload_valid.csv` - valid data rows
  - `payload_invalid.csv` - invalid/negative scenarios
- `configs/qa.env` - environment configuration for `BASE_URL` and timeout
- `conftest.py` - pytest fixture setup for `api_client`

## Prerequisites

- Python 3.8 or newer
- Internet access to reach the target API endpoint
- `pip` available for installing dependencies

## Setup

1. Open a terminal at the project root.
2. Install Python dependencies:

```powershell
python -m pip install -r requirements.txt
```

3. If Playwright browser dependencies are required by your environment, install them as well:

```powershell
python -m playwright install
```

4. Confirm `configs/qa.env` contains the correct API base URL:

```text
BASE_URL=https://loandefaultpredictionapp.onrender.com/predict
TIMEOUT=120000
```

> Note: The `APIHelper` class loads this file and uses `BASE_URL` for all requests.

## Running Tests

Run the full suite from the repository root:

```powershell
pytest
```

Run a specific test module:

```powershell
pytest tests/test_Functional.py
```

Run tests with HTML reporting:

```powershell
pytest --html=reports/report.html --self-contained-html
```

Run tests in parallel using xdist:

```powershell
pytest -n auto
```

## What is Tested

- Successful prediction responses for valid payloads
- Response structure and expected keys (`prediction`, `probability`)
- Correct HTTP status codes for invalid methods and wrong endpoints
- Loan default classification behavior
- Payload validation for missing and malformed fields
- Data-driven invalid payload scenarios from CSV

## Notes

- The API client wrapper in `utils/api_helper.py` exposes `get`, `post`, `put`, `patch`, and `delete` methods.
- The framework is designed to be easy to extend with new endpoints, data, and assertions.
- Test configuration is centralized in `configs/qa.env`, making it simple to switch environments.
