import os
import json
from typing import Literal
from groq import Groq
from groq.types.chat import ChatCompletionMessageParam
from dotenv import load_dotenv
from pydantic import BaseModel, Field

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

class ClinicReply(BaseModel):
    summary: str = Field(description="a short summary of what the patient wants")
    intent: Literal["book_appointment", "ask_hours", "other"] = Field(description="only one of book_appointment, ask_hours or other")
    next_question: str = Field(description="the question our assistant should ask next")

system_prompt = "You are a friendly front-desk assistant for a clinic. Fill every field in the form. Respond only with a JSON object matching: summary, intent, next_question. The intent must be exactly one of: book_appointment, ask_hours, other."

print("Chatbot (type 'quit' to exit):")
while True:
    user_prompt = input("You: ")
    if user_prompt.lower() == "quit":
        break
    messages_going_to_llm: list[ChatCompletionMessageParam] = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": user_prompt}
    ]
    completion = client.chat.completions.create(
        model="qwen/qwen3.8-27b",
        max_completion_tokens=2048,
        messages=messages_going_to_llm,
        response_format={"type": "json_object"}
    )
    raw = completion.choices[0].message.content
    reply = ClinicReply.model_validate_json(raw)
    
    print("Intent:", reply.intent)
    if reply.intent == "book_appointment":
        print("App: start the booking")
    elif reply.intent == "ask_hours":
        print("App: share the clinic hours")
    else:
        print("App: pass it to the front desk")
    print("Next question:", reply.next_question)
