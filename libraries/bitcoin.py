
import sys
import os
import requests

try:
    bitcoin = float(sys.argv[1])
except IndexError:
    sys.exit("Missing command-line argument")
except ValueError:
    sys.exit("Command-line argument is not a number")

api_key = os.getenv("COINCAP_API_KEY")

if not api_key:
    sys.exit("Missing API key")

try:
    url = "https://rest.coincap.io/v3/assets/bitcoin"

    response = requests.get(
        url,
        params={"apiKey": api_key}
    )

    response.raise_for_status()

    data = response.json()

    price = float(data["data"]["priceUsd"])

except requests.RequestException:
    sys.exit("API request failed")

amount = bitcoin * price

print(f"${amount:,.4f}")
