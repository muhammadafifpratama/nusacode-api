import requests
from config.config import *

def test_edit_favorite_airport(token):
    headers = {
        "Authorization": f"Bearer token={token}"
    }
    payload = {
        "note": "sudah di update nih",
    }
    response = requests.patch(f"{base_url}/favorites/49695",headers=headers,json=payload)
    assert response.status_code == 200
    print(response.status_code)
    print(response.text)