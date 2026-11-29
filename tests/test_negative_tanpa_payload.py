import requests
from config.config import *

def test_airport_distance():
    response = requests.post(f"{base_url}/airports/distance")
    assert response.status_code == 422