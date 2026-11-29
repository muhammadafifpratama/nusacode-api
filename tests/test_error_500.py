import requests
from config.config import *

def test_error500(token):
    headers = {
        "X-Simulate": "server-error"
    }
    response = requests.delete(f"{base_url}favorites/clear_all",headers=headers)
    assert response.status_code == 500