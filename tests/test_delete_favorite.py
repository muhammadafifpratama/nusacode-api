import requests #import request
from config.config import * #ini base url harus terus diimport karena ga ada di fixture

def test_delete_paporit_id(token): # bikin class namanya get paporit jangan lupa nama class depannya harus test_ kalo ga ga kebaca 
    headers = { #semua yang di header masukin sini
        "Authorization" : f"Bearer token={token}" #di python itu ada yang namanya F-Strings (formatted string literal)
    }
    response = requests.delete(f"{base_url}favorites/49797",headers=headers)
    # print(response.status_code)
    print(response.text)
    # print("apakah disini muncul")
    assert response.status_code == 204
# print("ini kenapa ga muncul")