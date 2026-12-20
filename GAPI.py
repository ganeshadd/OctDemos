from google import genai

#Key to access API
Api_key= "Your API Key"

#Connect with the Key
client =genai.Client(api_key=Api_key)

#Consume the Models
def call_llm(prompt):
    response=client.models.generate_content(
        model="gemini-3.6-flash",
        contents=prompt
    )
    return response.text

#Take User Input
user_input =input("Enter the instruction: ") #call_llm("Hello, how are you?")
print("user Input: \n",user_input)

# Call the LLM function
result =call_llm(user_input)
print("*****Ai Response****")
print(result)