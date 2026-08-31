from tmdb import data_tools

movies = [
    {"title": "A", "vote_average": 7.0, "popularity": 10, "release_date": "2020-01-01"},
    {"title": "B", "vote_average": 8.5, "popularity": 30, "release_date": "2020-05-05"},
    {"title": "C", "vote_average": 5.0, "popularity": 20, "release_date": "2021-01-01"},
]


def test_filter_by_min_rating():
    result = data_tools.filter_by_min_rating(movies, 7.0)
    assert [m["title"] for m in result] == ["A", "B"]


def test_top_n_by_popularity():
    result = data_tools.top_n_by_popularity(movies, 2)
    assert [m["title"] for m in result] == ["B", "C"]


def test_average_rating():
    assert round(data_tools.average_rating(movies), 2) == round((7.0 + 8.5 + 5.0) / 3, 2)
    assert data_tools.average_rating([]) == 0.0


def test_count_by_release_year():
    assert data_tools.count_by_release_year(movies) == {"2020": 2, "2021": 1}