# Selenium SauceDemo Tests

Python UI automation tests for SauceDemo using Selenium and pytest. The tests cover login and the checkout flow, with test data loaded from an Excel workbook.

## Project structure

```text
.
├── New/
│   └── test.py
└── docs/
    └── Sample.xlsx
```

`docs/Sample.xlsx` is required by the test script.

## Requirements

- Python
- Microsoft Edge
- Selenium
- pytest
- openpyxl

Install the Python packages:

```bash
python -m pip install selenium pytest openpyxl
```

## Excel test data

Create `docs/Sample.xlsx` with these two worksheets. Put headers in the first row and test data starting in the second row.

### Login worksheet

| Username           | Password           |
| ------------------ | ------------------ |
| Your test username | Your test password |

### Customer worksheet

| First name | Last name | ZIP code |
| ---------- | --------- | -------- |
| Test       | Customer  | 12345    |

Keep the same number of data rows in both worksheets. Use test data only.

## Run the tests

From the repository root, run:

```bash
python -m pytest New/test.py
```

> **Note:** The current test script catches exceptions and prints them, so pytest may not report every failure as a failed test.
