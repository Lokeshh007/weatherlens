import os
import requests
from flask import Flask, render_template, request
from dotenv import load_dotenv
from Util_Functions import (
    wind_degree_to_direction,
    unix_timestamp_to_localtime,
    convert_temperature,
)

load_dotenv()

app = Flask(__name__)

OWM_API_KEY = os.getenv("OPENWEATHER_API_KEY", "")

# Map OWM weather condition IDs to emojis
def weather_emoji(weather_id):
    if 200 <= weather_id <= 232:
        return "⛈️"
    elif 300 <= weather_id <= 321:
        return "🌦️"
    elif 500 <= weather_id <= 531:
        return "🌧️"
    elif 600 <= weather_id <= 622:
        return "❄️"
    elif 700 <= weather_id <= 781:
        return "🌫️"
    elif weather_id == 800:
        return "☀️"
    elif weather_id == 801:
        return "🌤️"
    elif weather_id in (802, 803):
        return "⛅"
    elif weather_id == 804:
        return "☁️"
    return "🌡️"


def fetch_weather(location):
    """Fetch weather data from OpenWeatherMap API."""
    if not OWM_API_KEY:
        return None, "API key not configured. Please set OPENWEATHER_API_KEY in your .env file."

    url = "https://api.openweathermap.org/data/2.5/weather"
    try:
        response = requests.get(
            url,
            params={"q": location, "appid": OWM_API_KEY, "units": "standard"},
            timeout=10,
        )
        data = response.json()
    except requests.exceptions.ConnectionError:
        return None, "Could not connect to the weather service. Check your internet connection."
    except requests.exceptions.Timeout:
        return None, "The weather service took too long to respond. Please try again."
    except requests.exceptions.RequestException:
        return None, "Could not retrieve weather data. Please try again."

    if not isinstance(data, dict):
        return None, "The weather service returned an unexpected response."

    code = str(data.get("cod", response.status_code))
    if code == "401":
        return None, "Invalid API key. Please update your OPENWEATHER_API_KEY in the .env file."
    if code == "404":
        return None, f"City \"{location}\" not found. Check the spelling and try again."

    if code != "200" or not response.ok:
        return None, "The weather service could not complete the request. Please try again."

    return data, None


def process_weather(data, unit="C"):
    """Extract and format weather fields from API response."""
    main   = data.get("main", {})
    wind   = data.get("wind", {})
    wind_speed = wind.get("speed")
    sys    = data.get("sys", {})
    tz     = data.get("timezone", 0)
    wid    = data["weather"][0]["id"] if data.get("weather") else 800

    return {
        "city":        data.get("name", "—"),
        "country":     sys.get("country", "—"),
        "description": data["weather"][0]["description"].capitalize() if data.get("weather") else "—",
        "emoji":       weather_emoji(wid),
        "temperature": convert_temperature(main.get("temp", 0), unit),
        "unit":        unit,
        "unit_symbol": "°C" if unit.upper() == "C" else "°F",
        "humidity":    f"{main.get('humidity', '—')} %",
        "wind_speed":  f"{wind_speed * 3.6:.1f} km/h" if wind_speed is not None else "—",
        "wind_dir":    wind_degree_to_direction(wind.get("deg", 0)),
        "sunrise":     unix_timestamp_to_localtime(sys.get("sunrise", 0), tz),
        "sunset":      unix_timestamp_to_localtime(sys.get("sunset", 0), tz),
    }


@app.route("/", methods=["GET", "POST"])
def index():
    weather = None
    error   = None
    city_query = ""
    unit = "C"

    if request.method == "POST":
        city_query = request.form.get("city", "").strip()
        unit       = request.form.get("unit", "C").upper()

        if not city_query:
            error = "Please enter a city name."
        elif unit not in ("C", "F"):
            error = "Temperature unit must be °C or °F."
        else:
            data, fetch_error = fetch_weather(city_query)
            if fetch_error:
                error = fetch_error
            else:
                weather = process_weather(data, unit)

    return render_template(
        "index.html",
        weather=weather,
        error=error,
        city_query=city_query,
        unit=unit,
    )


if __name__ == "__main__":
    app.run()
