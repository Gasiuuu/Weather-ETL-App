import requests

class WeatherService:
    def __init__(self, api_key):
        self.api_key = api_key
        self.base_url = "https://api.openweathermap.org/data/2.5/weather"

    def get_weather(self, city):

        params = {
            'q': f"{city},pl",
            'appid': self.api_key,
            'units': 'metric'
        }
        try:
            response = requests.get(self.base_url, params=params)
            if response.status_code == 200:
                return response.json()
        except requests.exceptions.RequestException as e:
            print(f"Błąd podczas pobierania danych pogodowych dla {city}: {e}")
            return None
        
    def get_all_voivodeship_weather(self, cities):

        weather_data = []
        for city in cities:
            data = self.get_weather(city)
            if data:
                weather_data.append(data)
        return weather_data