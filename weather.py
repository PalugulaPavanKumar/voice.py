import requests

def get_weather(city):

    try:
        geo_url = "https://geocoding-api.open-meteo.com/v1/search"

        geo_response = requests.get(
            geo_url,
            params={"name": city, "count": 1},
            timeout=10
        )

        geo_data = geo_response.json()

        if not geo_data.get("results"):
            return "Sorry, city not found."

        place = geo_data["results"][0]

        weather_url = "https://api.open-meteo.com/v1/forecast"

        response = requests.get(
            weather_url,
            params={
                "latitude": place["latitude"],
                "longitude": place["longitude"],
                "current": "temperature_2m"
            },
            timeout=10
        )

        data = response.json()

        temperature = data["current"]["temperature_2m"]

        return f"The temperature in {city} is {temperature} degrees Celsius."

    except Exception:
        return "Unable to get weather information."