# Country Explorer CLI

A command-line tool that loads data on every country in the world and lets you search, filter and export it.

## API
REST Countries API (https://restcountries.com). A free API key is required.

## Install and run
1. Create and activate a virtual environment:
   python3 -m venv venv
   source venv/bin/activate
2. Install dependencies: pip install -r requirements.txt
3. Set your API key: export RESTCOUNTRIES_API_KEY="your_key_here"
4. Run the program: python3 main.py

## How to use it
- Option 1, Search by name: type part of a country name to see its capital, region and population.
- Option 2, Filter by region: enter a region such as Europe to see its countries, largest population first.
- Option 3, Export cleaned data to CSV: cleans the data and saves it to output/countries_clean_YYYY-MM-DD.csv, then shows how many countries were exported and how many invalid records were skipped.
- Option 4, Quit.

Bad input, like an empty search, an unknown region or an invalid menu choice, shows a message instead of crashing.

## Extension: Option B (Data Cleaning and CSV Export)
Menu option 3 cleans the country data and exports it to a dated CSV file in the output/ folder using csv.DictWriter. A sample export is included in this repository at output/countries_clean_2026-12-22.csv.

## Data Cleaning Decisions
Fields included: name, capital, region and population. I left out the other API fields because the CLI only uses these four.

- name: A record with a blank name, or the placeholder "Unknown", is dropped. A row with no name can't be searched or identified, so it isn't useful in the exported file.
- population: Converted to an integer (type coercion) because the API data can't be assumed to be clean. If it can't be converted, or it is negative, I drop the record instead of guessing a replacement, since a population can't be a negative number and a made-up value would make the CSV misleading. If the API leaves population out entirely, my parsing step sets it to 0 earlier, and the record is kept.
- capital: A missing capital is replaced with "N/A" and the country is kept. Some places legitimately have no capital, such as the United States Minor Outlying Islands, so dropping them would remove real countries, and "N/A" keeps every row in the same shape.
- region: A missing, blank or "N/A" region is replaced with "Unknown" and the record is kept. I used "Unknown" here but "N/A" for capital on purpose. A territory with no capital really doesn't have one, while every country should belong to some region, so a missing region means the data is missing.
- Results on the real data: 254 countries processed, 0 rejected, 5 with no capital, 0 with no region. None of the rejection rules triggered on today's data, but I kept them so the program still works if the API sends bad data later.

## Demo video
https://youtu.be/gdQACU9tz74?si=KT9jmHhh2-Rcee0q
