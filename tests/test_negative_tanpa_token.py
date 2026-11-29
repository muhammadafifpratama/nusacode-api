import requests #import request
from config.config import * #ini base url harus terus diimport karena ga ada di fixture

def test_get_paporit(token): # bikin class namanya get paporit jangan lupa nama class depannya harus test_ kalo ga ga kebaca 
    response = requests.get(f"{base_url}favorites")
    assert response.status_code == 401
# print("ini kenapa ga muncul")