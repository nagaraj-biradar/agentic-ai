import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

# user_prompt = "In one sentence, what is a large language model?"
#
# print("Method 1:")
# completion = client.chat.completions.create(
#     model="qwen/qwen3.8-27b",
#     max_completion_tokens=2048,
#     messages=[{"role": "user", "content": user_prompt}]
# )
# print(completion.choices[0].message.content)

system_prompt = "You are a friendly teacher. Explain things so a 10-year-old can understand, in one short sentence."

print("Chatbot (type 'quit' to exit):")
while True:
    user_prompt = input("You: ")
    if user_prompt.lower() == "quit":
        break
    completion = client.chat.completions.create(
        model="qwen/qwen3.8-27b",
        max_completion_tokens=2048,
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt}
        ]
    )
    print(f"Bot: {completion.choices[0].message.content}")