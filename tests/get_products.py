import requests

url = "https://api.practicesoftwaretesting.com/products"

response = requests.get(url, timeout=10)
payload = response.json()

total = payload.get("total") if isinstance(payload, dict) else None

print("Status code:", response.status_code)
print("Total:", total)