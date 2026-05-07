import os
import time
import json
import requests
from jsonschema import validate

BASE_URL = os.getenv("BASE_URL", "https://petstore.swagger.io/v2")


def load_schema(name):
    with open(os.path.join("tests", "schemas", name), "r", encoding="utf-8") as file:
        return json.load(file)


def test_user_login_contract():
    user_id = int(time.time())
    username = f"qa_user_{user_id}"
    payload = {
        "id": user_id,
        "username": username,
        "firstName": "QA",
        "lastName": "Intern",
        "email": "qa@example.com",
        "password": "secret",
        "phone": "1234567890",
        "userStatus": 1,
    }

    create = requests.post(f"{BASE_URL}/user", json=payload, timeout=10)
    assert create.status_code == 200

    login = requests.get(
        f"{BASE_URL}/user/login?username={username}&password=secret", timeout=10
    )
    assert login.status_code == 200
    validate(login.json(), load_schema("user_login.json"))
