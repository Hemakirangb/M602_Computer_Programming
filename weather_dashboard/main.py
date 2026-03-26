from weather_api import WeatherAPI
from favorites_manager import FavoritesManager
from gui import WeatherGUI

API_KEY = "c4ef65f1b9b5b86e825fe587185b706b"

api = WeatherAPI(API_KEY)
fav_manager = FavoritesManager()

app = WeatherGUI(api, fav_manager)

app.run()