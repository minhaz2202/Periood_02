import requests

def get_weather(city, api_key):
    url = "https://api.openweathermap.org/data/2.5/weather"
    params = {
        "q": city,
        "appid": api_key,
        "units": "metric"
    }
    response = requests.get(url, params=params)
    response.raise_for_status()
    return response.json()

def main():
    api_key = "3f95891ff71055555e76ebadf93bfr22"
    city = input("Enter city name: ").strip()
    try:
        data = get_weather(city, api_key)
        description = data["weather"][0]["description"]
        temp_c = data["main"]["temp"]
        print(f"Weather in {city}: {description}, {temp_c:.1f}°C")
    except requests.exceptions.HTTPError as http_err:
        print("Error fetching weather data:", http_err)
    except Exception as err:
        print("An error occurred:", err)

if __name__ == "__main__":
    main()
