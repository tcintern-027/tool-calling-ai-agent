import os

import requests
from dotenv import load_dotenv
from langchain_core.tools import tool

load_dotenv()


@tool
def get_weather(city: str) -> str:
    """
    Get the current weather for a city using OpenWeather.

    Use this tool when the user asks about:
    - current weather
    - temperature
    - feels-like temperature
    - humidity
    - wind
    - weather conditions

    Input should be a city name, for example:
    Lahore, Islamabad, Karachi, or London.
    """

    api_key = os.getenv("OPENWEATHER_API_KEY")

    if not api_key:
        return "Weather tool error: OPENWEATHER_API_KEY is not configured."

    # Make Lahore/other Pakistani cities unambiguous.
    if city.strip().lower() in {
        "lahore",
        "islamabad",
        "karachi",
        "peshawar",
        "quetta",
        "multan",
        "faisalabad",
        "rawalpindi",
    }:
        city_query = f"{city},PK"
    else:
        city_query = city

    url = "https://api.openweathermap.org/data/2.5/weather"

    params = {
        "q": city_query,
        "appid": api_key,
        "units": "metric",
        "lang": "en",
    }

    try:
        response = requests.get(
            url,
            params=params,
            timeout=10,
        )

        if response.status_code == 401:
            return "Weather tool error: OpenWeather API key is invalid or not activated."

        if response.status_code == 404:
            return f"Weather tool error: Could not find the city '{city}'."

        response.raise_for_status()

        data = response.json()

        location_name = data["name"]
        country = data["sys"]["country"]

        temperature = data["main"]["temp"]
        feels_like = data["main"]["feels_like"]
        humidity = data["main"]["humidity"]
        pressure = data["main"]["pressure"]

        weather_description = data["weather"][0]["description"]

        wind_speed = data["wind"]["speed"]
        wind_direction = data["wind"].get("deg")

        visibility = data.get("visibility")

        result = (
            f"Current weather in {location_name}, {country}: "
            f"{temperature:.1f}°C, {weather_description}. "
            f"Feels like {feels_like:.1f}°C. "
            f"Humidity is {humidity}%. "
            f"Wind speed is {wind_speed:.1f} m/s."
        )

        if wind_direction is not None:
            result += f" Wind direction is {wind_direction}°."

        result += f" Atmospheric pressure is {pressure} hPa."

        if visibility is not None:
            result += f" Visibility is {visibility / 1000:.1f} km."

        return result

    except requests.Timeout:
        return "Weather tool error: OpenWeather request timed out."

    except requests.ConnectionError:
        return "Weather tool error: Could not connect to OpenWeather."

    except requests.RequestException as exc:
        return f"Weather tool error: {exc}"

    except (KeyError, TypeError, ValueError) as exc:
        return f"Weather tool error: Invalid response from OpenWeather: {exc}"

    except Exception as exc:
        return f"Weather tool error: {exc}"