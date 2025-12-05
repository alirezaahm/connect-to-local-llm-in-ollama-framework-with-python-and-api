"""

# 14040808 | Thursday

This is series of progress of python script to connect and interact
with local LLMs with python.

"""
import ollama 
#print(ollama.__version__)

# check for sending message to ollama that installed locally
response = ollama.chat(model="llama3:1b", 
                       messages=[{"role": "user", 
                                  "content": "hello, how are you?"}])

