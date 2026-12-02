import requests

url = "https://api.mymemory.translated.net/get"

response = requests.get(
    url,
    params={
        "q": "Hello",
        "langpair": "en|it"
    }
)

print("URL:", response.url)

data = response.json()

print("Translation:", data["responseData"]["translatedText"])
print("API status:", data["responseStatus"])