# API Testing Basics

A beginner-friendly API testing project using **Python, Requests, and Pytest**. This project demonstrates how to perform and validate basic HTTP operations through automated tests.

## Concepts Covered

- **GET:** Retrieve data from API endpoints.
- **POST:** Send JSON data to an API.
- **PUT:** Update existing resources.
- **DELETE:** Delete resources.
- **Pytest Parameterization:** Run the same test with multiple inputs.
- **Assertions:** Validate HTTP response status codes.
- **API Client Class:** Organize HTTP methods into a reusable Python class.

## Technologies Used

- Python
- Requests
- Pytest
- JSONPlaceholder (Practice REST API)

## Project Structure

```text
API_Testing_Basics/
├── api_testing_basics.py
└── README.md
```

## Installation

Install the required Python libraries:

```bash
pip install requests pytest
```

## Execution

Run the test file using:

```bash
pytest -v -s api_testing_basics.py
```

## Test Coverage

| HTTP Method     |   Test Cases | Expected Status |
| --------------- | -----------: | --------------: |
| GET             |            3 |             200 |
| POST            |            3 |             201 |
| PUT             |            3 |             200 |
| DELETE          |            3 |             200 |
| **Total** | **12** |                 |

## API Used

[JSONPlaceholder](https://jsonplaceholder.typicode.com/) – A free fake REST API for practicing HTTP requests and API testing.

## Key Learning

This project helped me understand how to organize API requests using Python classes, automate test execution using Pytest, parameterize test cases, and validate API responses through assertions.
