#standard library imports
import json
import os
#third party imports
from openai import OpenAI
from dotenv import load_dotenv
#local imports
from tools import TOOLS,run_tool
from Utilities.utilities import log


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
    for step in range(MAX_STEPS):
        response = client.chat.completions.create(
            model=os.getenv("MODEL"),
            messages=messages,
            tools=TOOLS
        )
        msg = response.choices[0].message
        if not msg.tool_calls:
            log(f"Step{step+1} model requested no tool call(s)")
            break
        log(f"Step{step+1} model requested{len(msg.tool_calls)}tool call(s)")
        messages.append(msg)
        for tool_call in msg.tool_calls:
            result = run_tool(tool_call)
              
            messages.append({
                "role": "tool",
                "tool_call_id": tool_call.id,
                "content": str(result)
            })
    else:
        #In python  Ran out of steps :The model never gave the final answer
        fallback ="Sorry, I couldn't find the answer within the allowed steps. Please try again."
        messages.append({
                "role": "assistant",
                "content": fallback
            })
        print("Assistant:"+fallback)
        continue
    messages.append({
        "role": "assistant",
        "content": msg.content
    })
    print("Assistant:"+(msg.content or ""))
