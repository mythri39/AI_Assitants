#standard library imports
import json
import os
from types import SimpleNamespace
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
MAX_STEPS = 6
messages.append(
    {
       "role":"system",
       "content":"""Act as general ai assistant, help the user with respect to any subject,You can:
    - Explain programming concepts.
    - Write and debug Python code.
    - Answer general knowledge questions.
    - Perform mathematical calculations.
    -For any questions about Zorvex policies ,benefits,medical cover,HR,hiring,tech processes,incident reports or travel expenes must call search_knowledge_base
    -After the answer , cite the source like (leave_policy.txt #5)
    - If the returned text does not contain the answer say exactly : i could find the answer about zorvex Technologies in th egiven knowledge base
    - Use available tools when necessary. what ever the  respond always in 100 words"""
    }
)
def stream_chat(history):
    stream = client.chat.completions.create(
      model = os.getenv("MODEL"),
      messages =history,
      tools=TOOLS,
      stream = True,
    )
    full_response = ""
    calls = {}
    label_printed = False
    #streaming started
    try:
     for chunk in stream:
        if not chunk.choices:
            continue
        delta = chunk.choices[0].delta
        #Content streaming :Do we have message (content)  form the LLM
        if delta.content:
            if not label_printed:
                print("Assistant:",end ="",flush =True)
                label_printed = True
            print(delta.content,end="",flush=True)
            full_response += delta.content
        #toolcalls
        for tc in (delta.tool_calls or []):
            obj = calls.setdefault(tc.index,SimpleNamespace(id=None,function=SimpleNamespace(name = "",arguments="")),)
            if tc.id:
                obj.id = tc.id
            if tc.function and tc.function.name:
                obj.function.name +=tc.function.name
            if tc.function and tc.function.arguments:
                obj.function.arguments+=tc.function.arguments
    except KeyboardInterrupt:
        print("\nResponse Stopped by you")
        calls = {}
    if label_printed:
        print()
    calls_list =[]
    for key in sorted(calls):
      calls_list.append(calls[key])

    return full_response,calls_list
            

def build_tool_calls_payload(tool_calls):
    """Converts collected tool calls into the dict format the API expects."""
    payload = []
    for tool_call in tool_calls:
        tool_call_dict = {
            "id": tool_call.id,
            "type": "function",
            "function": {
                "name": tool_call.function.name,
                "arguments": tool_call.function.arguments,
            },
        }
        payload.append(tool_call_dict)
    return payload


while True:
    user_input = input("\nMy3:")

    if user_input.lower() in ["exit", "quit", "bye", "goodbye"]:
        break

    messages.append({
        "role": "user",
        "content": user_input
    })

    # Chained tool calling
    for step in range(MAX_STEPS):

        full_response, tool_calls = stream_chat(messages)

        # No tool calls: model has given its final answer
        if not tool_calls:
            print("Assistant:", full_response)

            messages.append({
                "role": "assistant",
                "content": full_response
            })
            break

        log(f"Step {step+1}: Model requested {len(tool_calls)} tool call(s)")

        # Append assistant message containing tool calls
        messages.append({
            "role": "assistant",
            "content": full_response or None,
            "tool_calls": build_tool_calls_payload(tool_calls)
        })

        # Execute requested tools
        for tool_call in tool_calls:

            result = run_tool(tool_call)

            messages.append({
                "role": "tool",
                "tool_call_id": tool_call.id,
                "content": str(result)
            })

    else:
        # Maximum steps exhausted without a final answer
        fallback = (
            "Sorry, I couldn't find the answer within "
            "the allowed steps. Please try again."
        )

        messages.append({
            "role": "assistant",
            "content": fallback
        })

        print("Assistant:", fallback)
        
