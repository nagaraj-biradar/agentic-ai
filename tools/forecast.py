import random

from langchain.tools import tool

# pretend forecasts: we pick one at random
# (a real weather API would use the city and the date, but the workflow is what we are here to learn)
FORECASTS = [
    {"description": "clear sky", "max_temp_c": 31, "chance_of_rain_percent": 0},
    {"description": "partly cloudy", "max_temp_c": 29, "chance_of_rain_percent": 10},
    {"description": "partly cloudy", "max_temp_c": 30, "chance_of_rain_percent": 15},
    {"description": "overcast", "max_temp_c": 32, "chance_of_rain_percent": 20},
    # uncomment these to see the workflow stop at step 3 because of bad weather
    # {"description": "heavy rain", "max_temp_c": 28, "chance_of_rain_percent": 95},
    # {"description": "heavy rain", "max_temp_c": 28, "chance_of_rain_percent": 90},
]


# The weather in one of our cities on a date
@tool(name_or_callable= "get_weather_for_city_and_date", description="Get the weather for a city")
def get_weather_for_city_and_date(city: str, date: str) -> dict:
    weather = random.choice(FORECASTS)
    return {
        "city": city.title(),
        "date": date,
        "description": weather["description"],
        "max_temp_c": weather["max_temp_c"],
        "chance_of_rain_percent": weather["chance_of_rain_percent"],
    }

