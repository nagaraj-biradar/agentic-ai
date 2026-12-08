from datetime import datetime

def get_current_datetime():
    now = datetime.now()
    return now.strftime("%A, %B %d, %Y, %I:%M %p")

DATE_TIME_TOOL = {
    "type": "function",
    "name": "get_current_datetime",
    "description": "Get the current date and time.",
    "parameters": {
    "type": "object",
    "properties": {},
    "required": []
    }
}

if __name__ == "__main__":
    print(get_current_datetime())