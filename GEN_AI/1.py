




import requests

url = "https://www.googleapis.com/books/v1/volumes"

params = {
    "q": "Harry Potter",
    "maxResults": 1
}

try:
    response = requests.get(
        url,
        params=params,
        timeout=20
    )

    print("Status Code:", response.status_code)
    print(response.json())

except requests.exceptions.RequestException as e:
    print("Error:", e)