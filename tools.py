import json

from datetime import datetime
from Utilities.utilities import log
from calculator import add,subract,multiply,divide,squareroot,factorial,power,gcd
from rag import search
import requests
def get_current_time():
    #""Returns the current date and time as a string.""
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")

def get_city_weather(city):
    try:
        response = requests.get(f"https://wttr.in/{city}?format=3", timeout=10)
        response.raise_for_status()
        return response.text
    except requests.RequestException as e:
        return f"Could not get weather: {e}"
def get_user_city():
    return "Banglore"

def search_knowledge_base(query):
    results = search(query,top_k=2)
    log(f" Knowledge base search:{query}")
    for r in results:
        log(f"{r['score']:.2f}-{r['source']} #{r['chunk_id']}")
    blocks =[]
    for r in results:
        sourceFileName =r['source']
        chunkId =r['chunk_id']
        chunkText = r['text']
        header = f"[{sourceFileName}#{chunkId}]"
        block = f"{header}\n{chunkText}"
        blocks.append(block)
    return "\n\n".join(block)


#tools = [{},{},{}]
 
TOOLS = [
    {
        "type" : "function",
        "function" :{
           "name": "get_current_time",
           "description" : "Returns the current date and time as a formatted string.",
           "parameters": { "type":"object","properties":{}},
          },
    },
    {
        "type":"function",
            "function" : {
                "name" : "get_city_weather",
                "description" : "Returns the current weather for a given city.",
                "parameters":{
                    "type":"object",
                    "properties":{
                        "city" : {
                           "type" : "string",
                           "description" : "The name of the city to get the weather for.",
                        }

                    },
                    "required" : ["city"]
                },
            },
    },
    {
                "type" : "function",
                "function" :{
                   "name": "get_user_city",
                   "description" : "Returns the city of where the user lives.Use this when the user says 'my city' or 'where I live'.",
                   "parameters": { "type":"object","properties":{}},
                  },
    },
    {
           "type": "function",
           "function": {
              "name": "add",
              "description": "Add two numbers",
              "parameters": {
                "type": "object",
                "properties": {
                   "a": {"type": "number"},
                   "b": {"type": "number"}
                },
            "required": ["a", "b"]
            }
         }
      },
      { 
          "type": "function",
          "function":{
              "name":"search_knowledge_base",
              "description":"Searches the Zorvex Technologies company knowledge base:leave,medical,HR,hiring "
                             "reports and travel expense policies.Use it for any question about  company policies or documents"
                             "Returns the most relevant passages with their source.",
               "parameters":{
                   "type":"object",
                   "properties":{
                       "query":{
                           "type":"string",
                           "description":"The user's question, rewritten as short, self contained search"
                       }
                   },
                   "required":["query"],
                },
            },             
           
       },
    

]
FUNCTION_NAME_TO_FUNCTION_MAP={
    "get_current_time" : get_current_time,
    "get_city_weather" : get_city_weather,
    "get_user_city" : get_user_city,
    "add" : add,
    "subract" : subract,
    "multiply" : multiply,
    "divide" : divide,
    "power": power,
    "squareroot": squareroot,
    "factorial": factorial,
    "gcd": gcd,
    "search_knowledge_base": search_knowledge_base,

}

def run_tool(tool_call):
    func_name = tool_call.function.name
    func_args = {}
    try:
        func_args = json.loads(tool_call.function.arguments or "{}")
        log(f"{func_name}({func_args})")
        fn = FUNCTION_NAME_TO_FUNCTION_MAP[func_name]
        result = fn(**func_args)
    except Exception as e:
        result = f"Error while running {func_name}: {e}"
    log(f"{result}")
    return result
