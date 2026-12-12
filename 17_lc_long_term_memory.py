from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain.messages import HumanMessage
from langgraph.checkpoint.memory import InMemorySaver
from prompts import build_system_prompt, few_shot_prompt
from tools import lc_tools
from middlewares import middleware_methods
from langchain_core.runnables import RunnableConfig

load_dotenv()

MODEL = "groq:openai/gpt-oss-20b"

# MODEL = "gemini/gemini-4-neon"

# SYSTEM_PROMPT = "You are a helpful assistant. Use the tools when question needs live data."

# checkpointer loads the chat's messages before each call and saves them after
# diff types of checkpointers - InMemorySaver, SqliteSaver, PostgresSaver, Redis & MongoDB savers
# "The checkpointer decides where the chat is saved. InMemorySaver keeps it in memory,
# so when we stop the program, it's gone.
# Later save-resume video we'll swap in one that saves to a file, and nothing else in our code changes."
# and once we get to our clinic-assistant, we will use PostgresSaver so all the chats gets saved
# into our Postgres database
inmemory_checkpointer = InMemorySaver()
# thread_id = input("Chat ID: ")
thread_id = input("Chat_1")
config: RunnableConfig = {"configurable": {"thread_id": thread_id}}

prompt = few_shot_prompt()
final_prompt = build_system_prompt(prompt)

agent = create_agent(model= MODEL, system_prompt= final_prompt, tools= lc_tools, middleware= middleware_methods, checkpointer= inmemory_checkpointer)
print(f"[LOG]: Chat started with {MODEL}, type quit to exit.")

while True:
    user_prompt = input("You: ")

    if user_prompt.lower() == "quit":
        print("[LOG] User typed quit, ending the chat.")
        break

    if user_prompt.lower() == "switch":
        thread_id = input("Chat ID: ")
        config = {"configurable": {"thread_id": thread_id}}
        print(f"[LOG] Switched to chat {thread_id}")
        continue

    result = agent.invoke({"messages": [HumanMessage(user_prompt )]}, config= config)
    for message in result["messages"]:
        print(f"[LOG] [RESPONSE] {message.type}: {message.content}")
        print("================================")

    ai_response = result["messages"][-1].content
    print("Bot: ",ai_response)
