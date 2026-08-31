import json
from tmdb.config import ConfigManager
from tmdb.api_client import TMDBClient
from tmdb import data_tools


class Pipeline:
    def __init__(self):
        self.config = ConfigManager()

    def run(self):
        client = TMDBClient(
            api_key=self.config.api_key,
            base_url=self.config.base_url,
            language=self.config.language,
        )
        movies = client.get_popular_movies(self.config.max_pages)

        report = {
            "total_movies": len(movies),
            "average_rating": data_tools.average_rating(movies),
            "top_10_by_popularity": [
                data_tools.summarise_movie(m)
                for m in data_tools.top_n_by_popularity(movies, 10)
            ],
            "count_by_release_year": data_tools.count_by_release_year(movies),
        }

        with open("movies_report.json", "w") as f:
            json.dump(report, f, indent=2)

        return report