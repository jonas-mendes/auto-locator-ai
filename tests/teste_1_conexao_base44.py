import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "../core"))

import requests
import config


headers = {
    "api_key": API_KEY,
    "Content-Type": "application/json"
}

res = requests.get(f"{BASE_URL}/Locator", headers=headers)
print("Status:", res.status_code)
print("Dados:", res.json())