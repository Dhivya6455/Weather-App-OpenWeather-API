
import os
import requests
from dotenv import load_dotenv

# Load API key from .env file
load_dotenv()
API_KEY = os.getenv("OPENWEATHER_KEY")

URL = "https://api.openweathermap.org/data/2.5/weather"


def get_weather(city):
    if not API_KEY:
        print("API key not found. Check your .env file.")
        return None

    try:
        response = requests.get(
            URL,
            params={
                "q": city,
                "appid": API_KEY,
                "units": "metric"
            },
            timeout=10
        )

        if response.status_code == 404:
            print("City not found. Please try again.")
            return None

        response.raise_for_status()
        return response.json()

    except requests.exceptions.RequestException:
        print("Network or API error. Please try again.")
        return None


def display_weather(data):
    print("\n===== WEATHER REPORT =====")
    print("City:", data.get("name", "Unknown"))

    main = data.get("main", {})
    weather = data.get("weather", [{}])[0]
    wind = data.get("wind", {})

    print("Temperature:", main.get("temp", "N/A"), "°C")
    print("Humidity:", main.get("humidity", "N/A"), "%")
    print("Weather:", weather.get("description", "N/A"))
    print("Wind Speed:", wind.get("speed", "N/A"), "m/s")


while True:
    city = input("\nEnter city name (blank to quit): ").strip()

    if not city:
        print("Weather app closed.")
        break

    data = get_weather(city)

    if data:
        display_weather(data)
