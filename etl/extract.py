import requests

def fetch_data(url: str):
    try:
        response = requests.get(url)
        print(f"Fetch data success")
    except Exception as e:
        print(f"Fetch data failed. {e}")

    return response.json()