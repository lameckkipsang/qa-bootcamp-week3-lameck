import sqlite3
import pytest
import requests

BASE_URL = "https://api.practicesoftwaretesting.com"


@pytest.fixture
def cart():
    create_response = requests.post(f"{BASE_URL}/carts", json={}, timeout=10)
    assert create_response.status_code in (200, 201), create_response.text

    create_body = create_response.json()
    cart_id = create_body.get("id") or create_body.get("data", {}).get("id")
    assert cart_id, f"Unexpected cart creation response: {create_body}"

    try:
        yield cart_id
    finally:
        requests.delete(f"{BASE_URL}/carts/{cart_id}", timeout=10)


@pytest.fixture
def db():
    conn = sqlite3.connect("file:data/shop.db?mode=ro", uri=True)
    try:
        yield conn
    finally:
        conn.close()