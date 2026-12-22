import requests

URL = "https://jsonplaceholder.typicode.com/posts/1"


def fetch_data(url=URL):
    """Return the JSON from url, or an empty dict if the request fails."""
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        return response.json()
    except (requests.RequestException, ValueError):
        return {}


if __name__ == "__main__":
    print("Fetched Post Title:", fetch_data().get("title", "No title found"))
