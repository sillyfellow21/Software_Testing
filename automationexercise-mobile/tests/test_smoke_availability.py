import os
import pytest
import requests

BASE_URL = os.getenv("BASE_URL", "https://www.automationexercise.com")

PATHS = [
    "/",
    "/products",
    "/view_cart",
    "/contact_us",
]


@pytest.mark.parametrize("path", PATHS)
def test_page_available(path):
    response = requests.get(BASE_URL + path, timeout=10)
    assert response.status_code == 200
