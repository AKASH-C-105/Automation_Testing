# Banking API Automation

A mini banking REST API project developed using **Flask** and tested using **Python Requests**.

This project simulates basic banking operations, including authentication, account balance retrieval, beneficiary management, money transfers, and transaction history.

## Technologies Used

- Python
- Flask
- Requests
- REST API
- JSON

## API Features

| Feature             | HTTP Method | Endpoint                      |
| ------------------- | ----------- | ----------------------------- |
| Login               | POST        | `/api/login`                |
| Account Balance     | GET         | `/api/accounts/101/balance` |
| Add Beneficiary     | POST        | `/api/beneficiaries`        |
| View Beneficiaries  | GET         | `/api/beneficiaries`        |
| Update Beneficiary  | PUT         | `/api/beneficiaries/{id}`   |
| Delete Beneficiary  | DELETE      | `/api/beneficiaries/{id}`   |
| Money Transfer      | POST        | `/api/transfers`            |
| Transaction History | GET         | `/api/transactions`         |

## Project Structure

```text
Banking_API_Automation/
├── bank_app.py
├── test_bank_get.py
├── test_bank_post.py
├── test_bank_put.py
├── test_bank_delete.py
└── README.md

```

## Installation

Install the required dependencies:

```bash
pip install flask requests
```

## Execution

**1. Start the Flask application:**

```bash
python bank_app.py
```

**2. Open another terminal and execute the API test files:**

```bash
python test_bank_get.py
python test_bank_post.py
python test_bank_put.py
python test_bank_delete.py
```

## Authentication

The application uses a demonstration Bearer Token for protected endpoints.

```text
Authorization: Bearer demo-token-123
```

## Test Evidence

### PUT API – Update Beneficiary

The PUT request successfully updates the beneficiary details and returns HTTP 200.

<img width="1420" height="495" alt="image" src="https://github.com/user-attachments/assets/5ffdbe26-cf94-4789-9efe-69869392c2d3" />

## Learning Outcomes

- Creating REST APIs using Flask.
- Sending GET, POST, PUT, and DELETE requests.
- Implementing Bearer Token authentication.
- Handling JSON request and response data.
- Validating HTTP status codes.
- Testing API functionality using Python Requests.

---

**Status:** Ongoing Practice
