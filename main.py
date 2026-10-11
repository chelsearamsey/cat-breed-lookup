import os #we need this to access environment viariables so we can load the API key from our .env file

import requests
from dotenv import load_dotenv

load_dotenv()
api_key = os.getenv("CAT_API_KEY")

headers = {
    "x-api-key": api_key
}

while True:
    breed = input("Enter a cat breed: ")

    url = "https://api.thecatapi.com/v1/breeds/search"

    params = {
        "q": breed
    }

    try:
        response = requests.get(
            url,
            headers=headers,
            params=params,
            timeout=10
        )
    except requests.exceptions.RequestException:
        print("The API could not be reached. Please check your internet connection.")
        continue

    if response.status_code == 200:
        breed_info = response.json()

        if breed_info:
            cat = breed_info[0]

            print(f"Name: {cat['name']}")
            print(f"Origin: {cat['origin']}")
            print(f"Life Span: {cat['life_span']} years")
            print(f"Temperament: {cat['temperament']}")
            print(f"Description: {cat['description']}")
        else:
            print(f"{breed} is not a valid cat breed.")
    else:
        print(f"API request failed. Status code: {response.status_code}")

    while True:
        search_again = input("Search for another breed? (y/n): ").strip().lower()

        if search_again == "y" or search_again == "n":
            break
        else:
            print("Please enter a valid input.")

    if search_again == "n":
        break