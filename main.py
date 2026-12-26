from config import api
from cities import cities
from weather_api import get_weather
from display import show_table

results = []

for city in cities:
    results.append({"name": city["name"], "weather": get_weather(city["lat"], city["lon"], api)})


show_table(results)
