
import os
from openai import OpenAI
from dotenv import load_dotenv
from tools import tools
load_dotenv()
client = OpenAI(
    base_url = os.getenv("BASE_URL"),
    api_key = os.getenv("API_KEY")
)
stream = client.chat.completions.create(
      model = os.getenv("MODEL"),
      messages =[
          {
              "role":"user",
              "content":"Tell me the weather of pune and delhi is in 100 words."
          }
      ],
      tools=os.getenv("Tools"),
      stream = True,
)
full_response = ""
for chunk in stream:
    if(not chunk.choices):
        continue
    piece = chunk.choices[0].delta.content
    delta = chunk.choices[0].delta
    if(delta.tool_calls):
        print(delta.tool_calls,end="",flush=True)
    if(piece):
       print(piece,end="",flush=True)
       full_response += piece

   