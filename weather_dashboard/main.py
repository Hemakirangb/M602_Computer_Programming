import os
import sys

from favorites_manager import FavoritesManager
from gui import WeatherGUI
from weather_api import WeatherAPI

# The API key is read from the environment, never from source code.
# Set it in your shell or in a local .env file (see .env.example).
API_KEY = os.environ.get("OPENWEATHER_API_KEY")

if not API_KEY:
    sys.exit(
        "OPENWEATHER_API_KEY is not set.\n"
        "Get a key at https://openweathermap.org/api and run:\n"
        "  export OPENWEATHER_API_KEY=your_key_here\n"
        "  python main.py"
    )

api = WeatherAPI(API_KEY)
fav_manager = FavoritesManager()

app = WeatherGUI(api, fav_manager)

app.run()
