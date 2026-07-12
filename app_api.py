import requests
import random

API_KEY = "bc1a2e89ee6cbff2ae5dcbb8854fede2"

def search_movie(movie_name):
    """جستجو فیلم - تا ۵ نتیجه"""
    try:
        url = f"https://api.themoviedb.org/3/search/movie?api_key={API_KEY}&query={movie_name}&language=fa-IR"
        response = requests.get(url, timeout=10)
        data = response.json()

        if data.get("results"):
            return data["results"][:5]
        return []
    except Exception as e:
        print("Search Error:", e)
        return []


def get_movie_details(movie_id):
    """جزئیات کامل فیلم + کارگردان"""
    try:
        movie_url = f"https://api.themoviedb.org/3/movie/{movie_id}?api_key={API_KEY}&language=fa-IR"
        movie_data = requests.get(movie_url).json()

        credits_url = f"https://api.themoviedb.org/3/movie/{movie_id}/credits?api_key={API_KEY}"
        credits_data = requests.get(credits_url).json()

        director = "نامشخص"
        for person in credits_data.get("crew", []):
            if person.get("job") == "Director":
                director = person.get("name")
                break

        movie_data["director"] = director
        return movie_data
    except Exception as e:
        print("Details Error:", e)
        return None


def get_random_movie():
    """فیلم تصادفی"""
    try:
        url = f"https://api.themoviedb.org/3/movie/popular?api_key={API_KEY}&language=fa-IR"
        data = requests.get(url).json()
        if data.get("results"):
            return random.choice(data["results"])
        return None
    except:
        return None