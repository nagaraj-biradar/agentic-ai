from llm_with_tools import ask_llm_with_tools
from memory import rolling_summary, store_chat
from prompts_cricket import build_agent_prompt
from prompts import build_system_prompt


agent_prompt = build_agent_prompt()
# when the chat starts, we load everything we saved in earlier chats, once
full_system_prompt = build_system_prompt(agent_prompt)

messages = [{"role": "system", "content": full_system_prompt}]

while True:
    question = input("User: ")
    if question.strip().lower() == "quit":
        # We need to summarize the chat before quitting.
        store_chat(messages)
        print("Saved this chat summary, so that we can use it in future chats.")
        break

    messages.append({"role": "user", "content": question})

    answer = ask_llm_with_tools(messages) or ""
    messages.append({"role": "assistant", "content": answer})

    messages = rolling_summary(messages)

    print("LLM:", answer)
    print()