import requests
from bs4 import BeautifulSoup

url = "http://news.ycombinator.com"
response = requests.get(url)
soup = BeautifulSoup(response.text, "html.parser")


headlines = soup.find_all("span", class_="titleline")
for headline in headlines:
    print(headline.text)

scores = soup.find_all("span", class_="score")
for score in scores:
    print(score.text)

stories = []
for headline, score in zip(headlines, scores):
    stories.append({
        "headline":headline.text,
        "score": int(score.text.split(" ")[0])
    })
print(stories)

sorted_stories = sorted(stories, key=lambda x: x['score'], reverse= True)


with open("headlines.txt", "w") as file:
   for story in sorted_stories:
        file.write(str(story["score"]) + " - " + story["headline"] + "\n")

