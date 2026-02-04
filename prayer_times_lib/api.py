import requests
from datetime import datetime

def get_prayer_times(latitude, longitude):
    """
    Fetches prayer times for the given coordinates using Aladhan API.
    """
    url = f"https://api.aladhan.com/v1/timings/{datetime.now().strftime('%d-%m-%Y')}"
    params = {
        'latitude': latitude,
        'longitude': longitude,
        'method': 4 # Umm Al-Qura University, Makkah
    }
    
    try:
        response = requests.get(url, params=params)
        response.raise_for_status()
        data = response.json()
        
        if data['code'] == 200:
            return data['data']['timings']
        else:
            print(f"API Error: {data['status']}")
            return None
    except Exception as e:
        print(f"An error occurred while fetching prayer times: {e}")
        return None
