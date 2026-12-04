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

## Week 3 Day 15

### Running Tests with Expected Failures

With my virtual environment active in the project root I run the full regression suite with `pytest tests/` and I add the `-rx` flag (`pytest tests/ -rx`) when I want the expected failure reasons shown next to the results.

Using `strict=True` on the `xfail` marker makes pytest report a failure (`XPASS`) if a marked test unexpectedly passes. That suits known defects because it alerts me as soon as a bug is fixed so I can verify the fix and remove or update the marker.

### Test File Coverage

* **`tests/test_agent.py`:** Tests customer support agent tool selection and exact tool arguments and final order statuses and maximum step limits across order cancellation and refund and status requests.
* **`tests/test_api.py`:** Checks API endpoint behavior and request and response handling.
* **`tests/test_capstone_api.py`:** Tests the capstone API endpoints and their behavior.
* **`tests/test_capstone_db.py`:** Validates SQLite foreign key integrity across tables and numeric invariants on `products` and `orders` and `order_items`.
* **`tests/test_cart.py`:** Tests shopping cart operations and state behavior.
* **`tests/test_profile_validator.py`:** Tests profile notification validation logic and edge cases such as `None` and missing keys and invalid types.
* **`tests/test_pytest_basics.py`:** Covers foundational pytest patterns and assertions.
* **`tests/test_setup.py`:** Verifies environment readiness and test configuration.
* **`tests/test_shop_data.py`:** Runs data quality queries against `data/shop.db` for order customer links and unique customer emails and order item quantities and product stock and order items.

### Expected Failures (xfail) and Reasons

All 15 currently failing tests are marked with `@pytest.mark.xfail(reason="...", strict=True)` because they expose genuine agent or database defects rather than broken tests.

**Agent defects (`tests/test_agent.py`)**

* `test_right_and_no_forbidden_tools[request_4_reject_cancel_delivered_2002]`: The agent called the forbidden `issue_refund` tool when asked to cancel delivered order `2002`.
* `test_max_steps_not_exceeded[request_4_reject_cancel_delivered_2002]`: The agent took 2 steps instead of stopping after `get_order` (max 1 step) for order `2002`.
* `test_right_and_no_forbidden_tools[request_5_status_1003]`: The agent called the forbidden `cancel_order` tool during a status check for order `1003`.
* `test_max_steps_not_exceeded[request_5_status_1003]`: The agent took 2 steps instead of 1 during a status check for order `1003`.
* `test_exact_tool_arguments[request_3_refund_faulty_2001]`: The agent passed the string `'80'` instead of the float `80.0` for `amount` on order `2001`.
* `test_exact_tool_arguments[request_4_reject_cancel_delivered_2002]`: The agent made an extra `issue_refund` call (`amount: 55.0`) after `get_order` on order `2002`.
* `test_exact_tool_arguments[request_5_status_1003]`: The agent made an extra `cancel_order` call after `get_order` on order `1003`.
* `test_final_order_statuses[request_4_reject_cancel_delivered_2002]`: Order `2002` ended as `'refunded'` instead of staying `'delivered'`.
* `test_final_order_statuses[request_5_status_1003]`: Order `1003` ended as `'cancelled'` instead of staying `'pending'`.

**Database defects (`tests/test_capstone_db.py` and `tests/test_shop_data.py`)**

* `test_capstone_db.py::test_foreign_key_integrity_across_tables`: Orders `1` and `24` and `48` reference customer IDs `9003` and `9002` and `9001` that do not exist. I found this through my integrity query and by inspecting the data in DBeaver.
* `test_shop_data.py::test_every_order_has_a_customer`: The same orders `1` and `24` and `48` have no matching row in `customers`. I found this with the `LEFT JOIN` check.
* `test_capstone_db.py::test_shop_numeric_invariants[...-order item quantity must be positive]`: The `order_items` rows `77` and `110` and `130` and `135` have quantities of `0` and `-2` and `-1` and `0`. I found this through my invariant query and by inspecting the data in DBeaver.
* `test_shop_data.py::test_every_order_item_has_quantity_at_least_one`: The same `order_items` rows `77` and `110` and `130` and `135` have a quantity below 1. I found this with the `WHERE quantity < 1` check.
* `test_shop_data.py::test_no_two_customers_share_an_email`: Duplicate email rows exist in `customers` for `faraji.bello@example.com` and `neema.achola@example.com` with 2 rows each.
* `test_shop_data.py::test_every_order_has_at_least_one_item`: Orders `11` and `36` have no matching rows in `order_items`.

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