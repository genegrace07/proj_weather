import requests
import os
from dotenv import load_dotenv

def weather_today():

    load_dotenv()

    api_keys = os.getenv("API_KEY")

    if api_keys:

        print('Weather Today')
        city = input('Enter city for weather forecast: ')

        weather_request = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={os.getenv("API_KEY")}&units=imperial"
        # print(weather_request)

        weather_requests = requests.get(weather_request).json()
        print(weather_requests)

    else:
        print('URL not found, Try again later')

weather_today()