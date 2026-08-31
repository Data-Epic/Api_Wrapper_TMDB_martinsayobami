import json
import os
from unittest.mock import patch
from tmdb.pipeline import Pipeline


@patch("tmdb.api_client.TMDBClient.get_popular_movies")
def test_pipeline_creates_report(mock_get_popular, tmp_path, monkeypatch):
    mock_get_popular.return_value = [
        {"title": "A", "vote_average": 7.0, "popularity": 10, "release_date": "2020-01-01"}
    ]
    monkeypatch.chdir(tmp_path)
    monkeypatch.setenv("TMDB_API_KEY", "fake")

    # copy a pipeline.cfg into tmp_path so ConfigManager can read it
    with open("pipeline.cfg", "w") as f:
        f.write("[tmdb]\nbase_url = https://api.themoviedb.org/3\nlanguage = en-US\nmax_pages = 1\n")

    pipeline = Pipeline()
    pipeline.run()

    assert os.path.exists("movies_report.json")
    with open("movies_report.json") as f:
        report = json.load(f)
    assert "total_movies" in report
    assert "average_rating" in report