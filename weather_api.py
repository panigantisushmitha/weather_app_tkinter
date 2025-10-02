import requests
from config import API_KEY, BASE_URL, UNITS

def get_weather(city: str) -> dict:
    """
    Fetch weather data for a given city from OpenWeatherMap API.
    """
    params = {
        "q": city,
        "appid": API_KEY,
        "units": UNITS
    }

    try:
        response = requests.get(BASE_URL, params=params, timeout=5)
        data = response.json()

        # If city not found
        if data.get("cod") == "404":
            return {"error": "❌ City not found. Please enter a valid city name."}

        # Extract important info
        weather = {
            "city": data["name"],
            "temperature": data["main"]["temp"],
            "description": data["weather"][0]["description"].title()
        }
        return weather

    except requests.exceptions.RequestException:
        return {"error": "⚠️ Network error. Please check your connection."}
