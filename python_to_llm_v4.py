"""

# 14040808 | Thursday

This is series of progress of python script to connect and interact
with local LLMs with python.

"""
"""

# 14040809 | Friday

Features:
1-This is series of progress of python script to connect and interact
with local LLMs with python.
2-I connect to the local LLM from Olama.
3-It can feed with JSON file.
4-pros: 
    a-fast and lightweight (works easily on CPU). 
    b-great for simple text understanding.
5-cons:
    a-has limited context (can only “see” maybe a few thousand tokens).
    b-will forget or ignore parts of long documents.


"""


import requests 
import json 

# ollama's default API endpoint 
url = "http://127.0.0.1:11434/api/generate"

# load JSON file 
with open("data.json", "r") as f:
    data = json.load(f)

# turn the JSON into readable text
context = ""
for video, frames in data.items():
    context += f"\n{video}:\n"
    for frame, text in frames.items():
        context += f" {frame}: {text}\n"

print("\n\ncontext loaded from JSON: ")
print(context)

while True:
    # take prompt as input
    questions = input("\n:::: ASK YOUR QUESTION :::: |> ")
    if not questions.strip():
        break

    #print("\n")

    # prompt = f"""
    #                 You are an assistant with access to the following data:

    #                 {context}

    #                 Now answer this question about the data:
    #                 {questions}
    #           """
    prompt = f"""
                    You are an expert in analyze the video content,
                    with access to the following data that are the
                    description about video frames:
                    {context}

                    Now answer this question about the data:
                    {questions}
              """
    payload = {

            "model": "gemma3:1b",
            "prompt": prompt,
    }

    # send request
    response = requests.post(url, json=payload, stream=True)

    print("\nmodel answer: \n")
    for line in response.iter_lines():
        if line:
            data = json.loads(line)
            if "response" in data:
                print(data["response"], end = "", flush=True)
    
    print("\n\nDone")
    print("\n" + "-" * 80)



    




