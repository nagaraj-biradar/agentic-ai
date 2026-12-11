from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain.messages import HumanMessage
from tools import lc_tools
from middlewares import middleware_methods

load_dotenv()

MODEL = "groq:openai/gpt-oss-20b"

# MODEL = "gemini/gemini-4-neon"

SYSTEM_PROMPT = "You are a helpful assistant. Use the tools when question needs live data."

agent = create_agent(model= MODEL, system_prompt= SYSTEM_PROMPT, tools= lc_tools, middleware= middleware_methods)
print(f"[LOG]: Chat started with {MODEL}, type quit to exit.")

while True:
    user_prompt = input("You: ")

    if user_prompt.lower() == "quit":
        print("[LOG] User typed quit, ending the chat.")
        break

    result = agent.invoke({"messages": [HumanMessage(user_prompt )]})
    for message in result["messages"]:
        print(f"[LOG] [RESPONSE] {message.type}: {message.content}")
        print("================================")

    ai_response = result["messages"][-1].content
    print("Bot: ",ai_response)
