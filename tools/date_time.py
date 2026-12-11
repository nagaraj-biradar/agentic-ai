from datetime import datetime

from langchain.tools import tool

@tool(name_or_callable= "get_current_datetime", description= "Get the current date and time.")
def get_current_datetime():
    now = datetime.now()
    return now.strftime("%A, %B %d, %Y, %I:%M %p")

