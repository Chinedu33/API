import requests


api_key = "c208d5db96f94f468e1d3134e9ef3187"
url = (
    "https://newsapi.org/v2/everything?"
    "q=tesla&"
    "from=2026-06-04&"
    "sortBy=publishedAt&"
    f"apiKey={api_key}"
)
headers = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/125.0.0.0 Safari/537.36"}

# Make request
request = requests.get(url, headers=headers)

# Get a dictionary with data
content = request.json()

# Access the articles titles and description
for article in content["articles"]:
    print(article["title"])