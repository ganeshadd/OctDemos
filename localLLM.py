#Import Library for Ollama LLM
#Entering content to track on 19-12-2026

import ollama

#Invoke local LLM using Ollama
def call_llm_ollama(prompt):
    response = ollama.generate(
        model="tinyllama",
        prompt=prompt
    )
    
    return response["response"]

user_input = input("Enter your prompt: ")
print("User input: \n", user_input)
print("LLM response: \n", call_llm_ollama(user_input))