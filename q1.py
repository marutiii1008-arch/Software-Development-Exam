# q1.py

def parse_ratings(data: str) -> list:
    """Parses a raw rating string into a list of (title, rating) tuples."""
    ratings = []
    # Split entries by comma
    entries = data.split(",")
    for entry in entries:
        if ":" in entry:
            title, rating_str = entry.split(":", 1)
            # Remove whitespace and convert rating to int
            ratings.append((title.strip(), int(rating_str.strip())))
    return ratings

def average_rating(ratings: list, title: str) -> float:
    """Calculates the average rating for a given title, rounded to 1 decimal place."""
    movie_ratings = [r for t, r in ratings if t == title]
    if not movie_ratings:
        return 0.0
    return round(sum(movie_ratings) / len(movie_ratings), 1)

def best_movie(ratings: list) -> str:
    """Returns the title of the movie with the highest average rating."""
    if not ratings:
        return ""
    # Get all unique titles
    titles = set(t for t, _ in ratings)
    # Find title with max average rating
    return max(titles, key=lambda title: average_rating(ratings, title))

def rating_counts(ratings: list) -> dict:
    """Returns a dictionary mapping each movie title to its number of ratings."""
    counts = {}
    for title, _ in ratings:
        counts[title] = counts.get(title, 0) + 1
    return counts


# --- Demo Block ---
if __name__ == "__main__":
    data = "Dune:8, Dune:9, Barbie:7, Dune:10, Barbie:9, Oppenheimer:9, Barbie:6"
    
    parsed = parse_ratings(data)
    print("Parsed Ratings:", parsed)
    print("Average Rating (Dune):", average_rating(parsed, "Dune"))
    print("Average Rating (Unknown):", average_rating(parsed, "Avatar"))
    print("Best Movie:", best_movie(parsed))
    print("Rating Counts:", rating_counts(parsed))


    