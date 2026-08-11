from langchain_core.tools import tool


WEATHER_DATA = {
    "lahore": {
        "temperature": "32°C",
        "condition": "Partly cloudy",
        "humidity": "55%",
    },
    "islamabad": {
        "temperature": "28°C",
        "condition": "Cloudy",
        "humidity": "65%",
    },
    "karachi": {
        "temperature": "31°C",
        "condition": "Sunny",
        "humidity": "60%",
    },
}


@tool
def get_weather(city: str) -> str:
    """
    Get the current weather information for a supported city.

    Use this tool when the user asks about weather or temperature.
    """
    city = city.strip().lower()

    if city not in WEATHER_DATA:
        supported_cities = ", ".join(WEATHER_DATA.keys())

        return (
            f"Weather data is not available for {city}. "
            f"Supported cities: {supported_cities}"
        )

    weather = WEATHER_DATA[city]

    return (
        f"Weather in {city.title()}: "
        f"{weather['temperature']}, "
        f"{weather['condition']}, "
        f"humidity {weather['humidity']}."
    )