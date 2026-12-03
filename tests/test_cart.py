import requests

BASE_URL = "https://api.practicesoftwaretesting.com"


def _get_first_product_id():
    response = requests.get(f"{BASE_URL}/products", timeout=10)
    assert response.status_code == 200
    items = response.json().get("data", [])
    assert items, "No products returned from /products"
    return items[0]["id"]


def test_add_product_to_cart_and_verify(cart):
    print(f"Cart ID: {cart}")
    product_id = _get_first_product_id()
    payload = {"product_id": product_id, "quantity": 1}

    add_response = requests.post(f"{BASE_URL}/carts/{cart}", json=payload, timeout=10)
    assert add_response.status_code in (200, 201), add_response.text

    get_response = requests.get(f"{BASE_URL}/carts/{cart}", timeout=10)
    assert get_response.status_code == 200

    cart_body = get_response.json()
    cart_items = cart_body.get("cart_items") or cart_body.get("data", {}).get("cart_items") or []
    product_ids = [
        item.get("product_id") or item.get("product", {}).get("id")
        for item in cart_items
    ]
    assert product_id in product_ids, f"Expected {product_id} in cart items: {cart_items}"


def test_missing_quantity_rejected(cart):
    print(f"Cart ID: {cart}")
    product_id = _get_first_product_id()
    payload = {"product_id": product_id}
    headers = {"Accept": "application/json"}

    response = requests.post(
        f"{BASE_URL}/carts/{cart}",
        json=payload,
        headers=headers,
        timeout=10,
    )
    print(response.status_code, response.text)
    assert response.status_code in (404, 422)
    assert (
        "quantity" in response.text.lower()
        or "not found" in response.text.lower()
    )