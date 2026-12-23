import csv
from datetime import datetime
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

def clean_record(country):
    """Return a cleaned copy of one country, or None if the record is invalid."""
    name = str(country.get("name", "")).strip()
    if name == "" or name == "Unknown":
        return None

    try:
        population = int(country.get("population", 0))
    except (TypeError, ValueError):
        return None
    if population < 0:
        return None

    capital = str(country.get("capital", "")).strip()
    if capital == "":
        capital = "N/A"

    region = str(country.get("region", "")).strip()
    if region == "" or region == "N/A":
        region = "Unknown"

    return {
        "name": name,
        "capital": capital,
        "region": region,
        "population": population,
    }


def clean_data(countries):
    """Clean every country. Returns the cleaned list and how many were rejected."""
    cleaned = []
    rejected = 0
    for country in countries:
        result = clean_record(country)
        if result is None:
            rejected += 1
        else:
            cleaned.append(result)
    return cleaned, rejected



def get_population(country):
    return country["population"]


def search_by_name(countries, term):
    term = term.lower()
    matches = []
    for country in countries:
        if term in country["name"].lower():
            matches.append(country)
    return matches


def filter_by_region(countries, region):
    region = region.lower()
    matches = []
    for country in countries:
        if country["region"].lower() == region:
            matches.append(country)
    return sorted(matches, key=get_population, reverse=True)


def display_results(results):
    if not results:
        print("No countries found.")
        return
    for country in results:
        print(
            f"{country['name']} — Capital: {country['capital']} | "
            f"Region: {country['region']} | Population: {country['population']:,}"
        )
def export_to_csv(countries, folder="output"):
    """Write cleaned countries to a dated CSV file. Returns the file path."""
    os.makedirs(folder, exist_ok=True)
    today = datetime.now().strftime("%Y-%m-%d")
    path = os.path.join(folder, f"countries_clean_{today}.csv")
    fieldnames = ["name", "capital", "region", "population"]

    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(countries)

    return path




def main():
    if not API_KEY:
        print("No API key found. Set RESTCOUNTRIES_API_KEY and try again.")
        return

    countries = process_data(fetch_data(API_KEY))
    if not countries:
        print("No data available. Exiting.")
        return

    while True:
        print("\n=== Country Explorer ===")
        print("1. Search by name")
        print("2. Filter by region")
        print("3. Export cleaned data to CSV")
        print("4. Quit")
        choice = input("Choose an option (1-4): ").strip()

        if choice == "1":
            term = input("Search: ").strip()
            if term == "":
                print("Please enter a search term.")
            else:
                display_results(search_by_name(countries, term))
        elif choice == "2":
            region = input("Enter a region (e.g., Africa, Asia, Europe): ").strip()
            display_results(filter_by_region(countries, region))
        elif choice == "3":
            cleaned, rejected = clean_data(countries)
            try:
                path = export_to_csv(cleaned)
            except OSError as error:
                print(f"Error: could not write the CSV file ({error}).")
            else:
                print(f"Exported {len(cleaned)} countries to {path} ({rejected} invalid records skipped).")
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid option. Please choose 1-4.")


main()
