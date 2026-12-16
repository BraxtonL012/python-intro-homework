# Country Explorer CLI

A command-line tool that loads data on every country in the world and lets you search or filter it.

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
- Option 3, Quit.

Bad input, like an empty search, an unknown region or an invalid menu choice, shows a message instead of crashing.
