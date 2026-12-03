from langchain_tavily import TavilySearch
from config import TAVILY_API_KEY, WEATHER_API_KEY
from langchain.tools import tool
from datetime import datetime
from zoneinfo import ZoneInfo
import requests
    

tavily_search = TavilySearch(max_results=5) # search the web using TavilySearch

@tool
def get_weather(city: str):
    """Get current weather for a city."""
    url = "https://api.openweathermap.org/data/2.5/weather"
    params = {
        "q": city,
         "appid": WEATHER_API_KEY,
         "units": "metric"
        }

    response = requests.get(url, params=params)
    data = response.json()

    if response.status_code != 200:
        return "Weather information not found."

    return (
        f"City: {data['name']}\n"
        f"Temperature: {data['main']['temp']}°C\n"
        f"Condition: {data['weather'][0]['description']}\n"
        f"Humidity: {data['main']['humidity']}%"
        )


@tool
def get_current_time(timezone: str):
    """Get the current date and time for any location using its timezone."""
    try:
        now = datetime.now(ZoneInfo(timezone))
        return now.strftime("%d %B %Y, %I:%M:%S %p %Z")
    except Exception:
        return "Invalid timezone. Try Asia/Kolkata, America/New_York, or Europe/London."
