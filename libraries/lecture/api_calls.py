import requests

def main():
    art = input("enter artwork: ")
    try:
        url = "https://api.artic.edu/api/v1/artworks/search"
        headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"
        }
        response = requests.get(url,{"q":art} ,headers=headers)
        response.raise_for_status
    except requests.HTTPError:
        print("could not complete request!")
        return

    content = response.json()
    for artwork in content["data"]:
        print(f"*{artwork['title']}")

main()
