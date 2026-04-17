import requests
from config import API_KEY, BASE_URL

headers = {
    "api_key": API_KEY,
    "Content-Type": "application/json"
}

# ── LOCATORS ──────────────────────────────────────────

def get_locators():
    res = requests.get(f"{BASE_URL}/Locator", headers=headers)
    return res.json()

def get_locator(locator_id):
    res = requests.get(f"{BASE_URL}/Locator/{locator_id}", headers=headers)
    return res.json()

def create_locator(data):
    res = requests.post(f"{BASE_URL}/Locator", json=data, headers=headers)
    return res.json()

def update_locator(locator_id, data):
    res = requests.put(f"{BASE_URL}/Locator/{locator_id}", json=data, headers=headers)
    return res.json()

# ── HEALING EVENTS ────────────────────────────────────

def register_healing_event(data):
    res = requests.post(f"{BASE_URL}/HealingEvent", json=data, headers=headers)
    return res.json()

def get_healing_events():
    res = requests.get(f"{BASE_URL}/HealingEvent", headers=headers)
    return res.json()
