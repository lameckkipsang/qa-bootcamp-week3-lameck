import requests


def test_get_products_status_total_and_first_item():
    url = "https://api.practicesoftwaretesting.com/products"

    response = requests.get(url, timeout=10)
    assert response.status_code == 200

    body = response.json()
    total = body.get("total")
    assert isinstance(total, (int, float)) and total > 0

    products = body.get("data")
    assert isinstance(products, list) and len(products) > 0

    first_product = products[0]
    assert isinstance(first_product.get("name"), str) and len(first_product["name"].strip()) > 0
    assert isinstance(first_product.get("price"), (int, float))