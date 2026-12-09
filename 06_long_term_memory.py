from llm_with_tools import ask_llm_with_tools
from memory import sliding_window, rolling_summary, store_chat
from prompts import build_system_prompt, zero_shot_prompt

prompt = zero_shot_prompt()

# when the chat starts, we load everything we saved in earlier chats, once
full_system_prompt = build_system_prompt(prompt)
print("   --- full system prompt ---")
print(full_system_prompt)
print("  --- end of full system prompt ---")

messages = [{"role": "system", "content": full_system_prompt}]

while True:
    question = input("User: ")
    if question.strip().lower() == "quit":
        # We need to summarize the chat before quitting.
        store_chat(messages)
        print("Saved this chat summary, so that we can use it in future chats.")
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