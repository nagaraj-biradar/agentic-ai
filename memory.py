import os

from dotenv import load_dotenv
from groq import Groq
from groq.types.chat import ChatCompletionMessageParam

load_dotenv()

client = Groq(api_key= os.getenv("GROQ_API_KEY"))

WINDOW = 4 # the number of messages to keep in the short term memory

# rolling summary: once the conversation reaches 10 messages, we summarize the older ones
SUMMARIZE_AT = 10 

# The system prompt for the summary: what to keep, what to drop, and how short it should be
summary_prompt = """You summarize a conversation between a user and an assistant, so the assistant can continue it later.

You may get an earlier summary at the top. Merge it with the new messages into ONE new summary.

Keep:
- Facts about the user: their name, where they live, what they like or prefer.
- What the user asked for, and the important answers (cities, stocks, dates, numbers).
- Anything the user asked to remember, or a question that is still not answered.

Drop:
- Greetings, small talk and thank-yous.
- Details nobody will need again.

Rules:
- Weather, stock prices and news change quickly, so say they were from earlier in the chat.
- Only write what is in the messages. Never make anything up.
- Write short bullet points, at most 8, in plain English."""

def sliding_window(messages):
    # System promt is always the first message, and it always stays
    system_prompt = messages[0]
    conversation = messages[1:]

    # the oldest messages fall off the desk
    # keep only last 4 messages of the conversation, plus the system prompt
    return [system_prompt] + conversation[-WINDOW:]


# Rolling summary: the conversation grows until it reaches 10 messages,
# then we squeeze the older ones into a summary and keep the last 4
def rolling_summary(messages):
    system_prompt = messages[0]
    conversation = messages[1:]

    # the conversation is still small, so we don't summarize yet
    if len(conversation) < SUMMARIZE_AT:
        return messages

    # everything except the last 4 messages falls off the desk, for example the first 6 of 10
    # (after the first time, this includes the old summary, so it gets folded into the new one)
    old_messages = conversation[:-WINDOW]
    summary = summarize(old_messages)

    # the summary goes right after the system prompt, then the last 4 messages
    summary_message = {
        "role": "system",
        "content": f"Summary of the earlier conversation: {summary}",
    }
    return [system_prompt, summary_message] + conversation[-WINDOW:]


def summarize(old_messages):
    print("=========== summarizing the old messages ===========")
    # we turn the old messages into plain text, one line per message, like "user: What's the weather in Atlanta?"
    old_chat = ""
    for message in old_messages:
        old_chat += f"{message['role']}: {message['content']}\n"

    # we send the old messages, and the LLM writes one short summary
    messages: list[ChatCompletionMessageParam] = [
        {"role": "system", "content": summary_prompt},
        {"role": "user", "content": old_chat},
    ]
    # response = client.responses.create(model="gpt-5.2", input=messages)
    response = client.chat.completions.create(
                model="qwen/qwen3.8-27b",
                max_completion_tokens=2048,
                messages=messages
            )
    return response.choices[0].message