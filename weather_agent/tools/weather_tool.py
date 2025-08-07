import datetime
import requests
from langchain_core.tools import tool


def _get_geocoding(location: str) -> dict:
    response = requests.get(f"https://geocoding-api.open-meteo.com/v1/search?name={location}", timeout=10)
    return dict(response.json()).get('results')[0]


@tool
def get_weather(location: str) -> str:
    """
    get today weather for location from open-meteo api
    """
    try:
        geocoding = _get_geocoding(location)
        city = geocoding.get('name')
        longitude = geocoding.get('longitude')
        latitude = geocoding.get('latitude')

        print(f"get weather for city: {city}, longitude: {longitude}, latitude: {latitude}")
        response = requests.get(
            f"https://api.open-meteo.com/v1/forecast?latitude={latitude}&longitude={longitude}&hourly=temperature_2m,precipitation_probability")
        data = dict(response.json())
        if data is not None:
            temperature = list(data["hourly"]["temperature_2m"])
            precip_probability = list(data["hourly"]["precipitation_probability"])
            return f"Il meteo a {city} per il {datetime.date.today()} ha temperature che vanno da {min(temperature)} a {max(temperature)} con probilità precipitazione del {max(precip_probability)}%."
        else:
            return f"Non ho previsioni disponibili per {city} in quella data."
    except Exception as ex:
        print(f"error! cause: {ex}")
    return "Non sono riuscito a recuperare le informazioni a causa di un errore nel server."
