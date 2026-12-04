import pytest
import requests

from conftest import BASE_URL


def _get_first_product_id():
    response = requests.get(f"{BASE_URL}/products", timeout=10)
    assert response.status_code == 200
    items = response.json().get("data", [])
    assert items, "No products returned from /products"
    return items[0]["id"]


def test_cart_lifecycle_create_add_get_delete(cart):
    cart_id = cart
    product_id = _get_first_product_id()

    add_resp = requests.post(
        f"{BASE_URL}/carts/{cart_id}",
        json={"product_id": product_id, "quantity": 1},
        timeout=10,
    )
    assert add_resp.status_code in (200, 201), add_resp.text

    get_resp = requests.get(f"{BASE_URL}/carts/{cart_id}", timeout=10)
    assert get_resp.status_code == 200

    cart_body = get_resp.json()
    assert cart_body.get("id") == cart_id
    cart_items = cart_body.get("cart_items") or cart_body.get("data", {}).get("cart_items") or []
    product_ids = [
        item.get("product_id") or item.get("product", {}).get("id")
        for item in cart_items
    ]
    assert product_id in product_ids, f"Expected {product_id} in cart items: {cart_items}"


@pytest.mark.parametrize(
    "use_valid_cart,payload,expected_statuses",
    [
        (
            False,
            {"product_id": "01HHJC7RERZ0M3VDGS6X9HM33A", "quantity": 1},
            (404, 422),
        ),
        (
            True,
            {"product_id": "01HHJC7RERZ0M3VDGS6X9HM33A", "quantity": 0},
            (404, 422),
        ),
        (
            True,
            {"product_id": "01HHJC7RERZ0M3VDGS6X9HM33A", "quantity": -1},
            (404, 422),
        ),
        (
            True,
            {"quantity": 1},
            (404, 422),
        ),
    ],
)
def test_invalid_cart_operations(cart, use_valid_cart, payload, expected_statuses):
    product_id = _get_first_product_id()
    request_payload = dict(payload)
    if "product_id" in request_payload:
        request_payload["product_id"] = product_id

    target_cart_id = cart if use_valid_cart else "nonexistent-cart-id-check"
    resp = requests.post(
        f"{BASE_URL}/carts/{target_cart_id}",
        json=request_payload,
        timeout=10,
    )
    assert resp.status_code in expected_statuses, resp.text