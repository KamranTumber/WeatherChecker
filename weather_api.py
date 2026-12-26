import requests


def get_weather(lat, lon, api_key):
    weather_url = "https://api.openweathermap.org/data/2.5/weather"
    params = {
        "lat": lat,
        "lon": lon,
        "appid": api_key,
        "units": "metric",
    }

    # No internet or too slow: this city is unavailable
    try:
        response = requests.get(weather_url, params=params, timeout=10)
    except requests.exceptions.RequestException:
        return None

    # Bad key: stop the app, because every city would fail
    if response.status_code == 401:
        raise SystemExit("API key rejected. Check config.py, or wait if the key is new.")

    # Any other problem: this city is unavailable
    if response.status_code != 200:
        return None

    data = response.json()
    return {
        "temp": data["main"]["temp"],
        "feels_like": data["main"]["feels_like"],
        "conditions": data["weather"][0]["description"],
        "wind_speed": data["wind"]["speed"],
        "timezone_offset": data["timezone"],
    }


# Test
#if __name__ == "__main__":
#   from config import api
#   print(get_weather(51.5074, -0.1278, api))