import requests

url = "https://thisurldoesnotexist.example.com"

try:
    response = requests.get(url)
except requests.exceptions.RequestException:
    print("Error: Could not reach the server. Check your connection and try again.")
else:
    if response.status_code != 200:
        print(f"Error: the server returned status code {response.status_code}.")
    else:
        print(response.json())
