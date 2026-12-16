import requests

API_KEY = "YOUR_API_KEY"

def get_news():

    url = "https://newsapi.org/v2/top-headlines"

    params = {
        "country": "in",
        "apiKey": API_KEY,
        "pageSize": 5
    }

    try:
        response = requests.get(
            url, params=params, timeout=10
        )

        data = response.json()

        if data.get("status") != "ok":
            return ["Unable to retrieve news."]

        articles = data.get("articles", [])

        if not articles:
            return ["No news available."]

        return [
            article["title"]
            for article in articles
            if article.get("title")
        ]

    except Exception:
        return ["News service is unavailable."]