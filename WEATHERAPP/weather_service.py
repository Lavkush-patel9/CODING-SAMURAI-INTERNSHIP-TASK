import requests
from datetime import datetime
import os
from dotenv import load_dotenv

load_dotenv() # Load environment variables from .env file

api_key = os.getenv("WEATHER_API_KEY")

def get_weather(city):
    base_url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"

    response = requests.get(base_url, timeout=10) # Make the API request with a timeout
    response.raise_for_status()
    data = response.json()

    weather_data = { # Extracted and formatted weather data
        "city": city.title(),
        "country": data['sys']['country'],
        "temp": data['main']['temp'],
        "feels_like": data['main']['feels_like'],
        "humidity": data['main']['humidity'],
        "pressure": data['main']['pressure'],
        "wind_speed": data['wind']['speed'],
        "description": data['weather'][0]['description'].capitalize(),
        "sunrise": datetime.fromtimestamp(data['sys']['sunrise']).strftime('%H:%M:%S'),
        "sunset": datetime.fromtimestamp(data['sys']['sunset']).strftime('%H:%M:%S'),
        "datetime": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }

    return weather_data # Return the weather data as a dictionary