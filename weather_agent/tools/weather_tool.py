import openmeteo_requests
import requests

openmeteo = openmeteo_requests.Client()


async def _get_geocoding(location: str) -> dict:
    print("getting geocoding...")
    response = requests.get(f"https://geocoding-api.open-meteo.com/v1/search?name={location}", timeout=10)
    print("geocoding response:", response.json())
    return response.json()[0]


async def get_weather(location: str, date: str) -> str:
    try:
        geocoding = await _get_geocoding(location)
        city = geocoding.get('name')
        longitude = geocoding.get('longitude')
        latitude = geocoding.get('latitude')

        print("getting weather...")
        response: list = openmeteo.weather_api(
            f"https://api.open-meteo.com/v1/forecast?latitude={latitude}&longitude={longitude}&hourly=temperature_2m,precipitation_probability",
            params={})
        print("weather response:", response)
        if response is not None and len(response) > 0:
            temperature = response[0].get("temperature_2m")
            precip_probability = response[0].get("precipitation_probability")
            return f"Il meteo a {city} per il {date} è: temperature che vanno da {min(temperature)} a {max(temperature)} con probilità precipitazione del {max(precip_probability)}%."
        else:
            return f"Non ho previsioni disponibili per {city} in quella data."
    except Exception as ex:
        print(ex)
    return "Non sono riuscito a recuperare le informazioni a causa di un errore nel server."
