import json

class FavoritesManager:

    def __init__(self, filename="favorites.json"):
        self.filename = filename

    def load_favorites(self):

        try:
            with open(self.filename, "r") as file:
                return json.load(file)
        except:
            return []

    def save_favorites(self, cities):

        with open(self.filename, "w") as file:
            json.dump(cities, file)