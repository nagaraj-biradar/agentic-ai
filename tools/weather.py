import requests

def get_weather(city:str):
    url = f"https://wttr.in/{city}?format=j1"
    data = requests.get(url, timeout=10).json()
    current = data["current_condition"][0]
    return {
        "city": city,
        "temperature_f": current["temp_F"],
        "feels_like_f": current["FeelsLikeF"],
        "description": current["weatherDesc"][0]["value"],
        "humudity": current["humidity"],
    }

WEATHER_TOOL = {
    "type": "function",
    "name": "get_weather",
    "description": "Get the current weather in a city.",
    "parameters": {
        "type": "object",
        "properties":{
            "city": {
                "type": "string", 
                "description": "The city, for example Atlanta"
            },
        },
        "required": ["city"],
    }
}

if __name__ == "__main__":
    city = "Atlanta"
    print(f"Getting the wather in {city}...")
    weather = get_weather(city)
    print(weather)