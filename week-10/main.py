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


def process_data(records):
    """Turn raw API records into a clean list of dictionaries."""
    countries = []
    for record in records:
        capitals = record.get("capitals")
        if capitals:
            capital = capitals[0].get("name", "N/A")
        else:
            capital = "N/A"
        countries.append({
            "name": record.get("names", {}).get("common", "Unknown"),
            "capital": capital,
            "region": record.get("region", "N/A"),
            "population": record.get("population", 0),
        })
    return countries
def main():
    if not API_KEY:
        print("No API key found. Set RESTCOUNTRIES_API_KEY and try again.")
        return
    records = fetch_data(API_KEY)
    countries = process_data(records)
    print(f"Parsed {len(countries)} countries.")
    print(countries[:3])


main()

