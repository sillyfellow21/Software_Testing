import os
import time
import json
import requests
from jsonschema import validate

BASE_URL = os.getenv("BASE_URL", "https://petstore.swagger.io/v2")


def load_schema(name):
    with open(os.path.join("tests", "schemas", name), "r", encoding="utf-8") as file:
        return json.load(file)


def test_create_and_get_pet_contract():
    pet_id = int(time.time())
    payload = {"id": pet_id, "name": "qa-pet", "status": "available"}

    create = requests.post(f"{BASE_URL}/pet", json=payload, timeout=10)
    assert create.status_code == 200

    get_pet = requests.get(f"{BASE_URL}/pet/{pet_id}", timeout=10)
    assert get_pet.status_code == 200
    validate(get_pet.json(), load_schema("pet.json"))
