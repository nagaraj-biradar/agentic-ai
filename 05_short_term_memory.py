from llm_with_tools import ask_llm_with_tools
from memory import sliding_window, rolling_summary


system_prompt = """You are a helpful assistant. Keep your answers short.
If you need the current date or time, use the get_current_datetime tool.
If you need the weather in a city, use the get_weather tool.
If you need a stock price, use the get_stock_price tool.
If you need the latest news, use the get_top_news tool.
"""

messages = [{"role": "system", "content": system_prompt}]

while True:
    question = input("User: ")
    if question.strip().lower() == "quit":
        break

    messages.append({"role": "user", "content": question})

    print("   --- Messages going to LLM ---   ")
    for message in messages[1:]:
        if message["role"] == "user":
            print(" User: ", message["content"])
        else:
            print(" Assistant: ", message["content"])

    answer = ask_llm_with_tools(messages) or ""
    messages.append({"role": "assistant", "content": answer})

    # Sliding window memory - keep only the last 4 messages in short term memory
    # messages = sliding_window(messages)

    # Rolling Summary
    messages = rolling_summary(messages)

    print("LLM:", answer)
    print()