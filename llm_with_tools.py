import json
import os

from dotenv import load_dotenv
from groq import Groq

from tools import run_tool, llm_tools

load_dotenv()
client = Groq(api_key= os.getenv("GROQ_API_KEY"))

# the most rounds we allow for one question, so a confused LLM can't loop forever
MAX_ROUNDS = 20


# we call the LLM, run every tool it asks for, and call it again until it has the answer
def ask_llm_with_tools(messages):
    round_number = 1
    while True:
        print(f"--- round {round_number} ---")

        # we send all the messages so far to the LLM
        groq_tools = []
        for tool in llm_tools:
            groq_tool = {
                "type": "function",
                "function": {
                    "name": tool["name"],
                    "description": tool["description"],
                    "parameters": tool["parameters"],
                },
            }
            groq_tools.append(groq_tool)

        response = client.chat.completions.create(
            model="openai/gpt-oss-20b",
            max_completion_tokens=2048,
            messages=messages,
            tools=groq_tools,
            parallel_tool_calls=False,
        )

        # we read the assistant message because Groq uses Chat Completions objects
        assistant_message = response.choices[0].message
        tool_calls = assistant_message.tool_calls

        # no tool requested means the LLM has the final answer
        if not tool_calls:
            print("LLM:", assistant_message.content)
            return assistant_message.content

        # we save the tool request so Groq can match it with the tool result
        message_tool_calls = []
        for tool_call in tool_calls:
            message_tool_call = {
                "id": tool_call.id,
                "type": tool_call.type,
                "function": {
                    "name": tool_call.function.name,
                    "arguments": tool_call.function.arguments,
                },
            }
            message_tool_calls.append(message_tool_call)

        messages.append({
            "role": "assistant",
            "content": assistant_message.content,
            "tool_calls": message_tool_calls,
        })

        # we run each tool request and add its result to the message history
        for tool_call in tool_calls:
            tool_name = tool_call.function.name
            tool_args = json.loads(tool_call.function.arguments)  # string to dict
            print("LLM asks for a tool:", tool_name, tool_args)

            try:
                result = run_tool(tool_name, tool_args)
            except ValueError as error:
                result = {"error": str(error)}
                print("The tool could not run:", error)
            else:
                print("Our code ran the tool:", result)

            # we add the tool result using the tool call id Groq gave us
            messages.append({
                "role": "tool",
                "tool_call_id": tool_call.id,
                "content": json.dumps(result),  # dict to string
            })

        round_number += 1

        # too many rounds means something went wrong, so we stop instead of looping forever
        if round_number > MAX_ROUNDS:
            return f"Sorry, I couldn't finish this in {MAX_ROUNDS} rounds."