# Weather App
Just a little project so I understand API's in python
Shows the current weather in the terminal for London, New York City, Tokyo, Los Angeles, Dubai and Barcelona.

![Weather app running in the terminal](image.png)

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

## Progress
I'm saving the weather results for a week in order to get data, then I will use matplotlib to plot the data
And then I might make it auto plot, but for now that's the plan.  
## Problems

| Message | Meaning |
|---|---|
| API key rejected | The key is wrong or not active yet |
| unavailable | No internet, too many requests, or a problem at OpenWeather |
