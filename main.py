import requests

def fetch_data(url):
    try:
        url = url + "/standings/football/fbs"
        
        response = requests.get(url)
        response.raise_for_status()

        return response.json()
    
    except requests.exceptions.RequestException as e:
        print(f"An error occurred: {e}")
        return None


if __name__ == "__main__":
    url = "https://ncaa-api.henrygd.me"

    stats = fetch_data(url)

    if stats:
        print(stats)
    else:
        print("Failed to fetch data.")