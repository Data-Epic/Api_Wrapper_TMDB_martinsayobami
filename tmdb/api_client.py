import requests


class TMDBError(Exception):
    """Custom exception for anything that goes wrong talking to TMDB."""
    pass


class TMDBClient:
    def __init__(self, api_key, base_url="https://api.themoviedb.org/3", language="en-US"):
        self.api_key = api_key
        self.base_url = base_url
        self.language = language

    def _get(self, endpoint, params=None):
        url = f"{self.base_url}{endpoint}"
        query = {"api_key": self.api_key, "language": self.language}
        if params:
            query.update(params)

        try:
            response = requests.get(url, params=query, timeout=10)
            response.raise_for_status()
        except requests.exceptions.HTTPError:
            status = response.status_code
            if status == 401:
                raise TMDBError("Invalid API key (401 Unauthorized).")
            elif status == 404:
                raise TMDBError("Resource not found (404).")
            else:
                raise TMDBError(f"TMDB returned an error: {status}")
        except requests.exceptions.RequestException as e:
            raise TMDBError(f"Network problem talking to TMDB: {e}")

        return response.json()

    def _get_paginated(self, endpoint, max_pages, extra_params=None):
        all_results = []
        page = 1

        while page <= max_pages:
            params = {"page": page}
            if extra_params:
                params.update(extra_params)

            data = self._get(endpoint, params)
            all_results.extend(data.get("results", []))

            total_pages = data.get("total_pages", 1)
            if page >= total_pages:
                break

            page += 1

        return all_results

    def get_popular_movies(self, max_pages):
        return self._get_paginated("/movie/popular", max_pages)

    def search_movies(self, query, max_pages=1):
        return self._get_paginated("/search/movie", max_pages, extra_params={"query": query})

    def get_movie_details(self, movie_id):
        return self._get(f"/movie/{movie_id}")