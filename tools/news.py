import requests

def get_top_news():
    url = "https://api.actuallyrelevant.news/api/stories"
    data = requests.get(url, timeout=30).json()
    top_5 = data["data"][:5]

    stories = []
    
    for story in top_5:
        stories.append({"title": story["title"], "summary": story["summary"]})

    return stories

NEWS_TOOL = {
    "type": "function",
    "name": "get_top_news",
    "description":"Get top 5 news stories right now.",
    "parameters": {
        "type": "object",
        "properties": {},
        "required": []
    }
}        

if __name__ == "__main__":
    print(f"Getting top 5 new stories")
    top_news = get_top_news()
    for story in top_news:
        print(f"-",story["title"])