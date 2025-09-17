import requests
from config import API_KEY, BASE_URL

class TMDBClient:
    def __init__(self):
        self.api_key = API_KEY
        self.base_url = BASE_URL

    def search_movie(self, title: str):
        url = f"{self.base_url}/search/movie"
        params = {
            "api_key": self.api_key,
            "query": title,
            "language": "en-US",
            "page": 1
        }

        response = requests.get(url, params=params)
        data = response.json()
        results = data.get("results", [])
        
        if not results:  # No movie found
            return None
        return data.get("results", [None])[0]

    def get_movie_details(self, movie_id: int):
        url = f"{self.base_url}/movie/{movie_id}"
        params = {"api_key": self.api_key, "language": "en-US"}
        return requests.get(url, params=params).json()

    def build_referer_url(self, movie_id: int, title: str) -> str:
        slug = title.lower().replace(" ", "-")
        return f"https://pstream.mov/media/tmdb-movie-{movie_id}-{slug}"
