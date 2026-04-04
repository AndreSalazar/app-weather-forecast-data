import requests
from dotenv import load_dotenv
import os

load_dotenv()
API_KEY = os.getenv("WEATHER_API_KEY")

def get_data(place, forecats_days=None, kind=None):
    url = f"http://api.openweathermap.org/data/2.5/forecast?q={place}&appid={API_KEY}"
    response = requests.get(url)
    data = response.json()
    filtered_data = data["list"]
    nr_vales = 8 * forecats_days
    filtered_data = filtered_data[:nr_vales]

    return filtered_data


if __name__ == "__main__":
    print(get_data(place="Tokyo", forecats_days=3, kind="Temperature"))
