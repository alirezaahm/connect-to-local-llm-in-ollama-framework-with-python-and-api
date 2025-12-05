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
3-It can feed with JSON file(medium).
4-pros: 
    a-fast and lightweight (works easily on CPU). 
    b-great for simple text understanding.
5-cons:
    a-has limited context (can only “see” maybe a few thousand tokens).
    b-will forget or ignore parts of long documents.
6-save the answer in json file.
7-use chunking (preparation for RAG)
8-here’s the problem:
    When JSON gets big, the model’s context window (a few thousand tokens) 
    won’t fit all data. So, instead of sending the whole JSON, it’ll:
    a-Split it into chunks (small text pieces).
    b-Store each chunk with an ID (like video1-frame2)
    c-


# system check: True 

"""


import json 
import os 


print("\n\n")

def json_to_chunks(file_path):
    # load the JSON file and split it into text chunks
    with open(file_path, "r") as f:
        data = json.load(f)

    chunks = []
    for video, frames in data.items():
        for frame, text in frames.items():
            chunk_id = f"{video}-{frame}"
            chunks.append({
                "id": chunk_id,
                "text": text.strip(),
            })
    return chunks



if __name__ == "__main__":
    chunks = json_to_chunks("data.json")
    print(json.dumps(chunks, indent=2, ensure_ascii=False))

