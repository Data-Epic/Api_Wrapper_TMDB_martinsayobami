def get_titles(movies):
    return [m.get("title") for m in movies]


def filter_by_min_rating(movies, min_rating):
    return [m for m in movies if m.get("vote_average", 0) >= min_rating]


def top_n_by_popularity(movies, n):
    return sorted(movies, key=lambda m: m.get("popularity", 0), reverse=True)[:n]


def average_rating(movies):
    if not movies:
        return 0.0
    total = sum(m.get("vote_average", 0) for m in movies)
    return total / len(movies)


def count_by_release_year(movies):
    counts = {}
    for m in movies:
        date = m.get("release_date", "")
        if len(date) >= 4:
            year = date[:4]
            counts[year] = counts.get(year, 0) + 1
    return counts


def summarise_movie(movie):
    date = movie.get("release_date", "")
    return {
        "title": movie.get("title"),
        "year": date[:4] if date else None,
        "rating": movie.get("vote_average"),
        "popularity": movie.get("popularity"),
    }