# QA Bootcamp: Week 3 starter

This repository holds my Week 3 work for the QA Bootcamp. It covers SQL data quality checks, Python basics and automated pytest testing against a hardware shop database.

## What's in here

| Folder | What it's for |
|---|---|
| `data/` | `shop.db`, a SQLite database for an online hardware shop (customers, products, orders, order_items). |
| `sql/` | Your SQL queries go here. |
| `python_basics/` | Your Python practice scripts go here. |
| `src/` | Code you will test: `chatbot/` (a returns-policy chatbot) and `agent/` (a customer-support agent). Treat both as black boxes: test them through their functions and don't read their code. |
| `tests/` | Your pytest tests. `test_setup.py` checks your environment is ready. |

## Week 3 Day 12: SQL Data Quality and Python Basics

* **sql/data-quality.sql:** Runs five core SQL data quality validation checks plus a stretch query against shop.db to catch invalid prices, missing customer links, broken order items, non-positive quantities, empty orders and mismatched order totals.
* **python_basics/:** Contains introductory Python scripts covering functions (`functions.py`), branching logic (`conditionals.py`) and dictionary operations (`dictionaries.py`).
* **src/profile_validator.py:** Ports the TypeScript profile notification validator into Python using safe dictionary `.get()` lookups and `isinstance()` checks so missing or null settings return `False` without raising errors.

## Week 3 Day 13: Running Tests and Test File Coverage

### Running Tests

Run the full pytest suite from the project root with `pytest -v`, or run the database quality checks directly with `pytest tests/test_shop_data.py -v`.

```bash
pytest -v
pytest tests/test_shop_data.py -v
```

Because `pytest.ini` puts `src` on the path, your tests can import the code directly:

```python
from chatbot import ask, all_answers
from agent import run_agent
```

### Test File Coverage

* **tests/conftest.py:** Provides shared fixtures including the `cart` fixture and the read-only `db` fixture connected to `data/shop.db`.
* **tests/test_shop_data.py:** Runs automated SQL data-quality checks against `data/shop.db` for customer order references, unique customer emails, order item quantities, product stock levels and order line items.

## Week 3 Day 14

`pytest` runs the regression tests in `tests/` and `pytest experiments/` runs today's experiments.

## You need

Python 3.9 or newer. Check with `python3 --version` (on Windows: `python --version`).

## Set up

Create a virtual environment in the project folder:

```bash
python3 -m venv venv
```

Activate it.

Mac or Linux:

```bash
source venv/bin/activate
```

Windows:

```
venv\Scripts\activate
```

Install the packages:

```bash
pip install -r requirements.txt
```