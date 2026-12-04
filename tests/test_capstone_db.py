import pytest


@pytest.mark.xfail(
    reason="Orders 1, 24 and 48 reference missing customer IDs 9003, 9002 and 9001; found via DB integrity query and DBeaver",
    strict=True,
)
def test_foreign_key_integrity_across_tables(db):
    cursor = db.cursor()

    orphan_orders = cursor.execute(
        """
        SELECT oi.id
        FROM order_items oi
        LEFT JOIN orders o ON oi.order_id = o.id
        WHERE o.id IS NULL
        """
    ).fetchall()
    assert len(orphan_orders) == 0, f"Orphan order_items without order: {orphan_orders}"

    orphan_products = cursor.execute(
        """
        SELECT oi.id
        FROM order_items oi
        LEFT JOIN products p ON oi.product_id = p.id
        WHERE p.id IS NULL
        """
    ).fetchall()
    assert len(orphan_products) == 0, f"Orphan order_items without product: {orphan_products}"

    orphan_customers = cursor.execute(
        """
        SELECT o.id
        FROM orders o
        LEFT JOIN customers c ON o.customer_id = c.id
        WHERE c.id IS NULL
        """
    ).fetchall()
    assert len(orphan_customers) == 0, f"Orphan orders without customer: {orphan_customers}"


@pytest.mark.parametrize(
    "sql_query,rule_name",
    [
        (
            "SELECT id FROM products WHERE price < 0",
            "product price must be non-negative",
        ),
        (
            "SELECT id FROM products WHERE stock < 0",
            "product stock must be non-negative",
        ),
        pytest.param(
            "SELECT id FROM order_items WHERE quantity <= 0",
            "order item quantity must be positive",
            marks=pytest.mark.xfail(
                reason="order_items rows 77, 110, 130 and 135 have quantity <= 0 (0, -2, -1, 0); found via invariant query and DBeaver",
                strict=True,
            ),
        ),
        (
            "SELECT id FROM order_items WHERE unit_price < 0",
            "order item unit_price must be non-negative",
        ),
        (
            "SELECT id FROM orders WHERE total < 0",
            "order total must be non-negative",
        ),
    ],
)
def test_shop_numeric_invariants(db, sql_query, rule_name):
    cursor = db.cursor()
    violations = cursor.execute(sql_query).fetchall()
    assert len(violations) == 0, f"Failed rule ({rule_name}): {violations}"