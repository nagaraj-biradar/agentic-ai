from dotenv import load_dotenv
from groq import Groq
from langchain.tools import tool
from pydantic import BaseModel, ConfigDict, Field

load_dotenv()
client = Groq()


# the form the second LLM call fills in (structured output, like in the structured output video)
class InviteMessage(BaseModel):
    model_config = ConfigDict(extra="forbid")

    subject: str = Field(description="The subject of the email to the user's friends")
    greeting: str = Field(description="The greeting of the email to the user's friends")
    email_body: str = Field(description="The body of the email to the user's friends")
    cricket_joke: str = Field(
        description="A short cricket joke to include in the email"
    )


# the second call has its own prompt: no tools, and none of our conversation
invite_prompt = """
You write short emails to a group of friends.
You will be given a cricket ground booking confirmation message.
Fill in every field.
Include all the information from the booking confirmation in the email body.
The subject should be a short and catchy subject line.
The greeting should be a friendly greeting.
The cricket joke should be a short and funny joke about cricket.
The email body should be two or three lines telling them which ground, which day and what time to turn up, and the booking confirmation number.
Make sure to add a note in there to a friend named Ravi to show up on time as he is always late, with a funny sarcastic note.
"""


# Prompt chaining: a second, separate LLM call
# the only thing it gets is the booking confirmation from the first call
@tool(name_or_callable="InviteMessage", description="Write a short invite message for the user's friends about a booking. Only call this once the user has said they want a message drafted.")
def draft_invite_message(booking_confirmation: str) -> dict:
    response = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        max_completion_tokens=2048,
        messages=[
            {"role": "system", "content": invite_prompt},
            {"role": "user", "content": booking_confirmation},
        ],
        response_format={
            "type": "json_schema",
            "json_schema": {
                "name": "invite_message",
                "strict": True,
                "schema": InviteMessage.model_json_schema(),
            },
        },
    )
    content = response.choices[0].message.content
    if content is None:
        return {"error": "The LLM did not give us a draft back."}

    draft = InviteMessage.model_validate_json(content)

    # model_dump turns the form into a plain dict, so it can go back to the first LLM as JSON
    return draft.model_dump()
