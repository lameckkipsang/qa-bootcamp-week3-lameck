def test_every_order_has_a_customer(db):
    query = """
    SELECT o.*
    FROM orders o
    LEFT JOIN customers c ON o.customer_id = c.id
    WHERE c.id IS NULL;
    """
    rows = db.execute(query).fetchall()
    assert len(rows) == 0, f"Found {len(rows)} orders without an existing customer: {rows}"


def test_no_two_customers_share_an_email(db):
    query = """
    SELECT email, COUNT(*) AS duplicate_count
    FROM customers
    GROUP BY email
    HAVING COUNT(*) > 1;
    """
    rows = db.execute(query).fetchall()
    assert len(rows) == 0, f"Found {len(rows)} duplicate email rows: {rows}"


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


def test_every_order_has_at_least_one_item(db):
    query = """
    SELECT o.*
    FROM orders o
    LEFT JOIN order_items oi ON o.id = oi.order_id
    WHERE oi.order_id IS NULL;
    """
    rows = db.execute(query).fetchall()
    assert len(rows) == 0, f"Found {len(rows)} orders with no items: {rows}"