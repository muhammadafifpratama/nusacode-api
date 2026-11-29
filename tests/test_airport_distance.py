import requests
from config.config import *

def test_airport_distance():
    payload = {
        "from" : "HLP",
        "to" : "NRT"
    }
    response = requests.post(f"{base_url}/airports/distance",json=payload)
    assert response.status_code == 200
    # print(response.status_code)
    # print(response.text)
    json_response = response.json()
    airport_keberangkatan = json_response["data"]["attributes"]["from_airport"]["name"] 
    airport_tujuan = json_response["data"]["attributes"]["to_airport"]["name"]
    total_jarak = json_response["data"]["attributes"]["kilometers"]
    jarak = str(total_jarak)
    # print(type(airport_keberangkatan))
    # print(type(airport_tujuan))
    # print(type(jarak))
    print("jarak antara bandara " + airport_keberangkatan + " dan bandara " + airport_tujuan +" adalah " + jarak +" kilometer ")
        