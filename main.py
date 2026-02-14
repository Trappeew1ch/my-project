import sys
from io import BytesIO
import requests
from PIL import Image
from map_utils import get_spn

toponym_to_find = " ".join(sys.argv[1:])

if not toponym_to_find:
    print("Введите адрес для поиска")
    sys.exit()

geocoder_api_server = "http://geocode-maps.yandex.ru/1.x/"
geocoder_params = {
    "apikey": "8013b162-6b42-4997-9691-77b7074026e0",
    "geocode": toponym_to_find,
    "format": "json"
}

response = requests.get(geocoder_api_server, params=geocoder_params)

if not response:
    print("Ошибка выполнения запроса к геокодеру")
    sys.exit()

json_response = response.json()
toponym = json_response["response"]["GeoObjectCollection"]["featureMember"][0]["GeoObject"]

toponym_coodrinates = toponym["Point"]["pos"]
lon, lat = toponym_coodrinates.split(" ")

spn = get_spn(toponym)

apikey = "f3a0fe3a-b07e-4840-a1da-06f18b2ddf13"
map_params = {
    "ll": f"{lon},{lat}",
    "spn": spn,
    "pt": f"{lon},{lat},pm2rdl",  # Красная метка в центре объекта
    "apikey": apikey,
}

map_api_server = "https://static-maps.yandex.ru/v1"
response = requests.get(map_api_server, params=map_params)

if not response:
    print("Ошибка выполнения запроса к Static API")
    sys.exit()

Image.open(BytesIO(response.content)).show()