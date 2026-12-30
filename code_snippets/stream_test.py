
import os
from openai import OpenAI
from dotenv import load_dotenv
from code_snippets.stream_test_tools import TOOLS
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
    
    if(piece):
       print(piece,end="",flush=True) #end makes our sentence to be in one line f
       full_response += piece
print("\nFull response:")
print(full_response)
 