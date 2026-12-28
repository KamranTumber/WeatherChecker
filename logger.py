# logger.py
# Saves weather readings to weather_log.csv, one row per city.
import os
import csv
from datetime import datetime, timezone


def save_readings(results):
    timestamp = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M")
    is_new = not os.path.exists("weather_log.csv")
    with open("weather_log.csv", "a", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        if is_new:
           writer.writerow(["timestamp", "city", "temperature", "feels_like", "conditions", "wind_speed"])

        for result in results:
            city = result["name"]
            weather = result["weather"]

            if weather is None:
                row = [timestamp, city, None, None, None, None]
            else:
                row = [timestamp, city, weather["temp"], weather["feels_like"], weather["conditions"], weather["wind_speed"]]

            writer.writerow(row)



