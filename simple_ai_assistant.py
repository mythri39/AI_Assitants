from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv() #by default looks for .env file
print("Using:", os.getenv("BASE_URL"), os.getenv("MODEL"))

client = OpenAI(
    base_url =os.getenv("BASE_URL"),
    api_key = os.getenv("API_KEY")
)
while True:
    user_input = input("\nMy3:")
    if user_input.lower() in ["exit","quit","bye","GoodBye"]:
        break
    response = client.chat.completions.create(
         model=os.getenv("MODEL"),
         messages=[
           {
            "role":"user",
            "content":user_input  
           }
        ]
    )
    print("Assistant:"+response.choices[0].message.content)
print(response.choices[0].message.role)