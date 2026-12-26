from datetime import datetime, timedelta, timezone


def local_time(offset):
    utc_time = datetime.now(timezone.utc)
    city_time = utc_time + timedelta(seconds=offset)
    return city_time.strftime("%H:%M")


def show_table(results):
    print(f"{'City':<15}{'Temperature (°C)':<20}{'Weather':<32}{'Local Time':<15}")
    print("-" * 82)

    for result in results:
        city = result["name"]
        weather = result["weather"]

        # This city failed, so show that and move on to the next one
        if weather is None:
            print(f"{city:<15}unavailable")
            continue

        temperature = weather["temp"]
        conditions = weather["conditions"]
        local_time_str = local_time(weather["timezone_offset"])
        print(f"{city:<15}{temperature:<20}{conditions:<32}{local_time_str:<15}")