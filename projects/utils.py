import requests

def search_places(query):
    if query:
        response = requests.get(f"https://api.artic.edu/api/v1/places/search?q={query}")
    else:
        response = requests.get("https://api.artic.edu/api/v1/places")
    try:
        json_data = response.json()
        places = json_data["data"]
        return places
    except Exception as e:
        print(f"Error fetching from Art Institute API: {e}")
        return []

def fetch_place_by_id(place_id):
    response = requests.get(f"https://api.artic.edu/api/v1/places/{place_id}")
    try:
        json_data = response.json()
        return json_data["data"]

    except Exception as e:
        print(f"Error fetching place by ID from Art Institute API: {e}")
        return None

