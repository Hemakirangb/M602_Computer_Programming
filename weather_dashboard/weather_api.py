import requests


class WeatherAPI:

    def __init__(self, api_key):
        self.api_key = api_key
        self.current_url = "https://api.openweathermap.org/data/2.5/weather"
        self.forecast_url = "https://api.openweathermap.org/data/2.5/forecast"


    def get_current_weather(self, city):

        params = {
            "q": city,
            "appid": self.api_key,
            "units": "metric"
        }

        try:
            response = requests.get(self.current_url, params=params)

            if response.status_code != 200:
                print("Error:", response.text)
                return None

            data = response.json()

            weather = {
                "city": data["name"],
                "temperature": data["main"]["temp"],
                "humidity": data["main"]["humidity"],
                "wind": data["wind"]["speed"],
                "description": data["weather"][0]["description"]
            }

            return weather

        except Exception as e:
            print("Error:", e)
            return None


    def get_forecast(self, city):

        params = {
            "q": city,
            "appid": self.api_key,
            "units": "metric"
        }

        try:
            response = requests.get(self.forecast_url, params=params)

            if response.status_code != 200:
                print("Error:", response.text)
                return None, None

            data = response.json()

            temps = []
            times = []

            for item in data["list"][:8]:
                temps.append(item["main"]["temp"])
                times.append(item["dt_txt"])

            return temps, times

        except Exception as e:
            print("Error:", e)
            return None, None