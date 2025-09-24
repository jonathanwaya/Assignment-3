import requests

# Example: Get public data from GitHub API
url = "https://api.github.com"

try:
    response = requests.get(url)
    if response.status_code == 200:
        data = response.json()
        print("API Response:", data)
    else:
        print("Failed to retrieve data. Status code:", response.status_code)
except requests.exceptions.RequestException as e:
    print("Request error:", e)