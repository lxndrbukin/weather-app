import requests

from dotenv import load_dotenv
import os

load_dotenv()
api_key = os.getenv('OPENWEATHER_API_KEY')

def weather():
    print("Welcome to Weatherly")
    print("To check the current weather enter a city name.\nState/country code may be required for your location\n(e.g. 'Birmingham, UK' for city in the United Kingdom)")
    city = input("Enter city name: ")
    response = requests.get(f'https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric')
    if response.status_code == 200:
        data = response.json()
        print(f"Current temperature in {city} is {data['main']['temp']}°C")
    else:
        print(f"Error: {response.status_code}")

if __name__ == "__main__":
    weather()