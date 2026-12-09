from tools.date_time import get_current_datetime, DATE_TIME_TOOL
from tools.weather import get_weather, WEATHER_TOOL
from tools.news import get_top_news, NEWS_TOOL
from tools.stocks import get_stock_price, STOCK_TOOL
from tools.remember import remember, REMEMBER_TOOL

# schemes of all the tools we have, so these get registered with LLM
llm_tools = [
    DATE_TIME_TOOL,
    NEWS_TOOL,
    STOCK_TOOL,
    WEATHER_TOOL,
    REMEMBER_TOOL
]

# Our code runs the tool the LLM asked for
def run_tool(name, args):
    if name =="get_weather":
        return get_weather(args["city"])
    if name == "get_current_datetime":
        return get_current_datetime()
    if name == "get_stock_price":
        return get_stock_price(args["symbol"])
    if name == "get_top_news":
        return get_top_news()
    if name == "remember":
        return remember(args["type"], args["key"], args["value"])