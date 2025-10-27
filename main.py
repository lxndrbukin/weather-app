import requests

from dotenv import load_dotenv
import os

load_dotenv()
api_key = os.getenv('OPENWEATHER_API_KEY')
response = requests.get(f'https://api.openweathermap.org/data/2.5/weather?q=London&appid={api_key}')

if response.status_code == 200:
    print(response.json())
else:
    print(f"Error: {response.status_code}")