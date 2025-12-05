"""

# 14040809 | Friday

Keyword-Based Retrieval (Mini-RAG)

Before we use fancy embeddings, we’ll start with something simple and transparent:
Find which chunks contain words that overlap with the user’s question.
This lets us:
Retrieve only the relevant chunks
Send them (not the whole JSON) to the LLM
Keep it all local and super lightweight

How it works:
Load your pre-chunked data (from Step 2)
Ask a question
Find the chunks whose text shares the most keywords with the question
Send only those chunks as context to the model (Gemma3:1b via Ollama)

Check system: This code work correctly.

"""



import json
import os 
import requests 
import re 
from collections import Counter 

def tokenize(text):
    # very simple tokenizer : lowercase + split on non-letters
    return re.findall(r"\b\w+\b", text.lower())

def keyword_similarity(query, text):
    # compute overlap between query and chunk text
    q_words = set(tokenize(query))
    t_words = set(tokenize(text))
    return len(q_words & t_words) # intersection count

def load_chunks(file_path):
    with open(file_path, "r") as f:
        return json.load(f)
    
# load ollama ( ollama confing )
ollama_url = "http://127.0.0.1:11434/api/generate"
model_name = "gemma3:1b"

# main loop
def retrieve_relevant_chunks(chunks, questions, top_k=3):
    # find top k chunks with highest keyword overlap
    scored = [(chunk, keyword_similarity(questions, 
                                         chunk["text"])) for chunk in chunks]
    scored = sorted(scored, key=lambda x: x[1], reverse= True)
    return [ c for c, score in scored[:top_k] if score>0]

def query_model(context, questions):
    prompt = f"""
                    You are an expert in analyze the video content,
                    with access to the following data that are the
                    description about video frames:
                    {context}

                    Now answer this question about the data:
                    {questions}
             """
    
    payload = {
        
            "model": model_name,
            "prompt": prompt,
            
            }
    
    response = requests.post(ollama_url, json=payload, stream=True)
    print("\nmodel answer is:\n")
    for line in response.iter_lines():
        if line:
            data = json.loads(line)
            if "response" in data:
                print(data["response"], end="", flush=True)
    
    print("\n" + "-"*80)


# run loop
if __name__ == "__main__":
    chunks = load_chunks("chunks.json") # load output from step 2
    print(f"loaded {len(chunks)} chunks.")

    while True:
        question = input("\nASK YOUR QUESTIONS ABOUT DATA > ").strip()
        if not question:
            break

        relevant = retrieve_relevant_chunks(chunks, question, top_k=3)

        if not relevant:
            print("No relevant chunks found. Try another question.")
            continue

        # Combine relevant chunks into context
        context = ""
        for ch in relevant:
            context += f"[{ch['id']}] {ch['text']}\n"

        print(f"\nUsing {len(relevant)} chunks as context:")
        for ch in relevant:
            print(f" - {ch['id']}")

        query_model(context, question)



