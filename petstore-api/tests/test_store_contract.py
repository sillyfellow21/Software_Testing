import os
import json
import requests
from jsonschema import validate

BASE_URL = os.getenv("BASE_URL", "https://petstore.swagger.io/v2")


def load_schema(name):
    with open(os.path.join("tests", "schemas", name), "r", encoding="utf-8") as file:
        return json.load(file)


def test_inventory_contract():
    response = requests.get(f"{BASE_URL}/store/inventory", timeout=10)
    assert response.status_code == 200
    validate(response.json(), load_schema("inventory.json"))
