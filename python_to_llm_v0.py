"""

# 14040808 | Thursday

This is series of progress of python script to connect and interact
with local LLMs with python.

"""


import requests 
import json 

# ollama's default API endpoint 
url = "http://127.0.0.1:11434/api/generate"

# prompt for the model 
payload = {

        "model": "gemma3:1b", # use the exact model name that downloaded
        "prompt": "learn me about Ubuntu."
}

# send POST request 
response = requests.post(url, json=payload, stream=True)

# read Ollama's streaming response
print("model output:\n")
for line in response.iter_lines():
    if line:
        data = json.loads(line)
        if "response" in data:
            print(data["response"], end="", flush=True)

print("\n\nDone.")




