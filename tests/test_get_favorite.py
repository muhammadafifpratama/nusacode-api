import requests #import request
from config.config import * #ini base url harus terus diimport karena ga ada di fixture

def test_get_paporit(token): # bikin class namanya get paporit jangan lupa nama class depannya harus test_ kalo ga ga kebaca 
    headers = { #semua yang di header masukin sini
        "Authorization" : f"Bearer token={token}" #di python itu ada yang namanya F-Strings (formatted string literal)
    }
    response = requests.get(f"{base_url}favorites",headers=headers)
    # print(response.status_code)
    print(response.text)
    # print("apakah disini muncul")
    assert response.status_code == 200
# print("ini kenapa ga muncul")