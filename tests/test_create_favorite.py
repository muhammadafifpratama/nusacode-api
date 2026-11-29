import requests
from config.config import *

def test_create_favorite_airport(token):
    headers = {
        "Authorization": f"Bearer token={token}"
    }
    payload = {
        "airport_id": "NRT",
        "note": "gini mas richard"
    }
    response = requests.post(f"{base_url}favorites",headers=headers,json=payload)
    # print(response.status_code)
    # print(response.text)
    assert response.status_code == 201