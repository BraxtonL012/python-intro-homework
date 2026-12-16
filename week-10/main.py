import os
import requests

API_URL = "https://api.restcountries.com/countries/v5"
FIELDS = "names.common,capitals,region,population"
API_KEY = os.environ.get("RESTCOUNTRIES_API_KEY")


def fetch_data(api_key):
    """Fetch all countries from the API. Returns a list of raw records, or [] on failure."""
    headers = {"Authorization": f"Bearer {api_key}"}
    records = []
    offset = 0
    more = True

    while more:
        url = f"{API_URL}?response_fields={FIELDS}&limit=100&offset={offset}"
        try:
            response = requests.get(url, headers=headers, timeout=10)
            response.raise_for_status()
        except requests.exceptions.RequestException as error:
            print(f"Error: could not fetch country data ({error}).")
            return []
        data = response.json()["data"]
        records.extend(data["objects"])
        more = data["meta"]["more"]
        offset += 100

    return records


def main():
    if not API_KEY:
        print("No API key found. Set RESTCOUNTRIES_API_KEY and try again.")
        return
    records = fetch_data(API_KEY)
    print(f"Fetched {len(records)} records.")


main()
