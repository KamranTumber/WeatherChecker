# Weather App

Shows the current weather in the terminal for London, New York City, Tokyo, Los Angeles, Dubai and Barcelona.

## Setup

You need Python 3 and your own free OpenWeather API key.

1. Get a key from [OpenWeather](https://openweathermap.org/api). A new key can take a couple of hours to start working.
2. Install the required package:

   ```
   pip install -r requirements.txt
   ```

3. Make a copy of `config.example.py` and name it `config.py`.
4. Open `config.py` and replace `your api key here` with your key.

## Run

```
python main.py
```

<!-- Once the app works, add a screenshot of the table here. Check that your key is not visible in it. -->

## Problems

| Message | Meaning |
|---|---|
| 401 | The key is wrong or not active yet |
| 429 | Too many requests, so wait a minute and try again |

<!-- Update this table to match the messages your app actually prints. -->
