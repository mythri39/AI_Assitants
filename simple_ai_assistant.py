from openai import OpenAI
from dotenv import load_dotenv
from tools import TOOLS, FUNCTION_NAME_TO_FUNCTION_MAP
import json
import os

load_dotenv() #by default looks for .env file


client = OpenAI(
    base_url =os.getenv("BASE_URL"),
    api_key = os.getenv("API_KEY")
)
messages = []
MAX_STEPS = 5
messages.append(
    {
       "role":"system",
       "content":"Act as mathematician and respond always in 20 words"
    }
)
while True:
    user_input = input("\nMy3:")
    if user_input.lower() in ["exit","quit","bye","goodbye"]:
        break
    messages.append(
        {
            "role": "user",
            "content": user_input
        }
    )
    # chained tool calling
    for _ in range(MAX_STEPS):
        response = client.chat.completions.create(
            model=os.getenv("MODEL"),
            messages=messages,
            tools=TOOLS
        )
        msg = response.choices[0].message
        if not msg.tool_calls:
            print("Assistant:" + (msg.content or ""))
            break

        messages.append(msg)
        for tool_call in msg.tool_calls:
            func_name = tool_call.function.name
            func_args = json.loads(tool_call.function.arguments or "{}")
            fn = FUNCTION_NAME_TO_FUNCTION_MAP[func_name]
            result = fn(**func_args)
            messages.append({
                "role": "tool",
                "tool_call_id": tool_call.id,
                "content": str(result)
            })
