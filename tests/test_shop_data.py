import pytest


@pytest.mark.xfail(
    reason="Orders 1, 24 and 48 have no matching customer row for IDs 9003, 9002 and 9001; found via LEFT JOIN check in test_shop_data.py",
    strict=True,
)
def test_every_order_has_a_customer(db):
    query = """
    SELECT o.*
    FROM orders o
    LEFT JOIN customers c ON o.customer_id = c.id
    WHERE c.id IS NULL;
    """
    rows = db.execute(query).fetchall()
    assert len(rows) == 0, f"Found {len(rows)} orders without an existing customer: {rows}"


@pytest.mark.xfail(
    reason="Duplicate customer emails for faraji.bello@example.com and neema.achola@example.com; found via GROUP BY email check",
    strict=True,
)
def test_no_two_customers_share_an_email(db):
    query = """
    SELECT email, COUNT(*) AS duplicate_count
    FROM customers
    GROUP BY email
    HAVING COUNT(*) > 1;
    """
    rows = db.execute(query).fetchall()
    assert len(rows) == 0, f"Found {len(rows)} duplicate email rows: {rows}"


@pytest.mark.xfail(
    reason="order_items rows 77, 110, 130 and 135 have quantity < 1; found via WHERE quantity < 1 check in test_shop_data.py",
    strict=True,
)
def test_every_order_item_has_quantity_at_least_one(db):
    query = """
    SELECT *
    FROM order_items
    WHERE quantity < 1;
    """
    rows = db.execute(query).fetchall()
    assert len(rows) == 0, f"Found {len(rows)} order items with quantity < 1: {rows}"


def test_no_product_has_negative_stock(db):
    query = """
    SELECT *
    FROM products
    WHERE stock < 0;
    """
    rows = db.execute(query).fetchall()
    assert len(rows) == 0, f"Found {len(rows)} products with negative stock: {rows}"


@pytest.mark.xfail(
    reason="Orders 11 and 36 have no matching rows in order_items; found via LEFT JOIN check in test_shop_data.py",
    strict=True,
)
def test_every_order_has_at_least_one_item(db):
    query = """
    SELECT o.*
    FROM orders o
    LEFT JOIN order_items oi ON o.id = oi.order_id
    WHERE oi.order_id IS NULL;
    """
    rows = db.execute(query).fetchall()
    assert len(rows) == 0, f"Found {len(rows)} orders with no items: {rows}"