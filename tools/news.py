from os import name

from langchain.tools import tool
import requests

@tool(name_or_callable="get_top_news", description= "Get top 5 news stories right now.")
def get_top_news():
    url = "https://api.actuallyrelevant.news/api/stories"
    data = requests.get(url, timeout=30).json()
    top_5 = data["data"][:5]

    stories = []
    
    for story in top_5:
        stories.append({"title": story["title"], "summary": story["summary"]})

    return stories

