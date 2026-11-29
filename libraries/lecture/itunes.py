import requests
import sys
import json

if len(sys.argv) != 2:
    sys.exit()

response = requests.get("https://apple.com/" + sys.argv[1])
print(response.json())
