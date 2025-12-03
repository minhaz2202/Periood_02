import requests

url = "https://api.chucknorris.io/jokes/random"
response = requests.get(url)
response.raise_for_status()
data = response.json()
print(data["value"])