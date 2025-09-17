from tmdb.client import TMDBClient
from primebox.fetcher import PrimeboxFetcher
from primebox.parser import PrimeboxParser
from player.streamer import VideoStreamer
from config import HEADERS


def main():
    # Ask user for the movie name
    movie_title = input("Enter a movie title: ").strip()

    # Step 1: Search TMDB
    tmdb = TMDBClient()
    movie = tmdb.search_movie(movie_title)
    if not movie:
        print("❌ Movie not found on TMDB")
        return

    movie_id = movie["id"]
    release_date = movie.get("release_date", "2025-01-01")
    year = release_date.split("-")[0]

    # Build params dynamically
    params = {
        "name": movie["title"],
        "year": year,
        "fallback_year": year
    }

    referer = tmdb.build_referer_url(movie_id, movie["title"])
    print(f"✅ Found: {movie['title']} ({year})")
    print("Referer:", referer)

    # Step 2: Fetch Primebox JSON
    fetcher = PrimeboxFetcher(params, referer)
    json_file = fetcher.fetch()

    # Step 3: Extract 720P link
    video_url = PrimeboxParser.get_720p_link(json_file)
    if not video_url:
        print("⚠️ No 720P link found in Primebox response")
        return
    print("🔗 Video URL:", video_url)

    # Step 4: Stream to player
    CF_CLEARANCE = "YOUR_CF_CLEARANCE_COOKIE"
    streamer = VideoStreamer(video_url, CF_CLEARANCE, HEADERS)
    streamer.stream()


if __name__ == "__main__":
    main()
