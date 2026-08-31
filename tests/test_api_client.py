import pytest
import requests
from unittest.mock import patch, MagicMock
from tmdb.api_client import TMDBClient, TMDBError


def make_response(json_data):
    mock = MagicMock()
    mock.json.return_value = json_data
    mock.raise_for_status.return_value = None
    return mock


@patch("requests.get")
def test_pagination_combines_results(mock_get):
    movie_a = {"id": 1, "title": "A"}
    movie_b = {"id": 2, "title": "B"}
    movie_c = {"id": 3, "title": "C"}
    page1 = make_response({"page": 1, "total_pages": 2, "results": [movie_a, movie_b]})
    page2 = make_response({"page": 2, "total_pages": 2, "results": [movie_c]})
    mock_get.side_effect = [page1, page2]

    client = TMDBClient(api_key="fake")
    result = client.get_popular_movies(max_pages=5)

    assert mock_get.call_count == 2
    assert result == [movie_a, movie_b, movie_c]


@patch("requests.get")
def test_max_pages_cap(mock_get):
    page1 = make_response({"page": 1, "total_pages": 100, "results": [{"id": 1}]})
    mock_get.side_effect = [page1]

    client = TMDBClient(api_key="fake")
    client.get_popular_movies(max_pages=1)

    assert mock_get.call_count == 1


@patch("requests.get")
def test_error_handling_raises_tmdb_error(mock_get):
    mock_response = MagicMock()
    mock_response.status_code = 401
    mock_response.raise_for_status.side_effect = requests.HTTPError()
    mock_get.return_value = mock_response

    client = TMDBClient(api_key="bad")
    with pytest.raises(TMDBError):
        client.get_popular_movies(max_pages=1)