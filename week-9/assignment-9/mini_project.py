import os
import requests

API_KEY = os.environ.get("RESTCOUNTRIES_API_KEY")

if not API_KEY:
    print("No API key found. Set RESTCOUNTRIES_API_KEY and try again.")
    exit()

BASE_URL = "https://api.restcountries.com/countries/v5"
FIELDS = "names.common,capitals,region,population"


def fetch_all_countries():
    headers = {"Authorization": f"Bearer {API_KEY}"}
    all_countries = []
    offset = 0
    more = True

    while more:
        url = f"{BASE_URL}?response_fields={FIELDS}&limit=100&offset={offset}"
        try:
            response = requests.get(url, headers=headers)
        except requests.exceptions.RequestException:
            print("Error: Could not reach the server. Check your connection and try again.")
            exit()

        if response.status_code != 200:
            print(f"Error: the API returned status code {response.status_code}.")
            exit()

        data = response.json()["data"]
        for item in data["objects"]:
            capitals = item.get("capitals")
            if capitals:
                capital = capitals[0].get("name", "N/A")
            else:
                capital = "N/A"
            all_countries.append({
                "name": item["names"]["common"],
                "capital": capital,
                "region": item.get("region", "N/A"),
                "population": item.get("population", 0),
            })

        more = data["meta"]["more"]
        offset += 100

    return all_countries


def print_country(country):
    print(
        f"{country['name']} — Capital: {country['capital']} | "
        f"Region: {country['region']} | Population: {country['population']:,}"
    )


def search_by_name(countries, term):
    term = term.lower()
    matches = []
    for country in countries:
        if term in country["name"].lower():
            matches.append(country)
    return matches


def get_population(country):
    return country["population"]


def filter_by_region(countries, region):
    region = region.lower()
    matches = []
    for country in countries:
        if country["region"].lower() == region:
            matches.append(country)
    return sorted(matches, key=get_population, reverse=True)


def main():
    countries = fetch_all_countries()

    while True:
        print("\n=== Country Explorer ===")
        print("1. Search by name")
        print("2. Filter by region")
        print("3. Quit")
        choice = input("Choose an option (1-3): ")

        if choice == "1":
            term = input("Search: ")
            matches = search_by_name(countries, term)
            if not matches:
                print("No countries found.")
            for country in matches:
                print_country(country)

        elif choice == "2":
            region = input("Enter a region (e.g., Africa, Asia, Europe): ")
            matches = filter_by_region(countries, region)
            if not matches:
                print("No countries found in that region.")
            for country in matches:
                print_country(country)

        elif choice == "3":
            print("Goodbye!")
            break

        else:
            print("Invalid option. Please choose 1-3.")


main()
