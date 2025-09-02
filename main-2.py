import requests
from types import SimpleNamespace
from pprint import pprint

# Mock location and date
location = SimpleNamespace(latitude=40.7128, longitude=-74.0060)  # New York City
date = "2025-09-01"

def get_weather_forecast():
    """Retrieves the weather using Open-Meteo API for a given location (city) and a date (yyyy-mm-dd). Returns a list dictionary with the time and temperature for each hour."""
    try:
        response = requests.get(f"https://api.open-meteo.com/v1/forecast?latitude={location.latitude}&longitude={location.longitude}&hourly=temperature_2m&start_date={date}&end_date={date}")
        data = response.json()
        pprint(data)
        result = {time: temp for time, temp in zip(data["hourly"]["time"], data["hourly"]["temperature_2m"])}
        pprint(result)
        return result
    except Exception as e:
        return {"error": str(e)}

get_weather_forecast()