import requests
api_key = 'f79014c32f434eef9da008bda1750b7f'
url = 'https://newsapi.org/v2/everything?q=tesla&sortBy=publishedAt&apiKey=f79014c32f434eef9da008bda1750b7f'

request = requests.get(url)
content = request.json()
#print(content['articles'])

for article in content['articles']:
    print(article['title'])
    print(article['description'])