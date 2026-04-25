import requests

query = input("What are you interested in today? ")
api = "17050d303b9a4f5abf5233f217063d4c"

url = f"https://newsapi.org/v2/everything?q={query}&from=2026-01-21&sortBy=publishedAt&apiKey={api}"

r = requests.get(url)

data = r.json()

articles = data["articles"]

for index, article in enumerate(articles):
    print(index+1, article["title"], article["url"])
    print("\n**************************************************\n")

