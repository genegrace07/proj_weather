import requests
import os
from dotenv import load_dotenv
from pprint import  pprint

def if_error(Exception):
    pass

def weather_today():

    load_dotenv()

    api_keys = os.getenv("API_KEY")

    try:
        if api_keys:

            print('=== Weather Today ===')
            city = input('Enter city for weather forecast: ')

            weather_request = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={os.getenv("API_KEY")}&units=imperial"
            # print(weather_request)

            weather_requests = requests.get(weather_request).json()

            print(f'\nCurrent weather data for {city}')
            print(f'The temp in {city} is: {weather_requests['main']['temp']}\nFeels like {weather_requests['main']['feels_like']} temp and {weather_requests['weather'][0]['description']}')
            print(f'The visibility is: {weather_requests['visibility']}')
            print()
            #pprint(weather_requests)

        else:
            print('URL not found, Try again later')
    except if_error(Exception) as error:
        print('Invalid url, try again in a minutes')

weather_today()