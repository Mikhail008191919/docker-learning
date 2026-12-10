import requests

response = requests.get("https://example.com", timeout=30)
print("Response code:", response.status_code)
