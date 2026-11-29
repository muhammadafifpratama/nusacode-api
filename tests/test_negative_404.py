import requests
from config.config import *

def test_get_airport_id():
    response = requests.get(f"{base_url}airport")
    assert response.status_code == 404