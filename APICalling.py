#API Integration Demo
from openai import OpenAI

client1 =OpenAI(api_key="Your API Key")


def call_llm(prompt):
    response =client1.chat.completions.create(
      model ="gpt-4.1-mini",
      messages= [
          {"role":"user","content":prompt}
      ]
    )
    return response.choices[0].message.content


user_input =input("Enter the instruction: ") #call_llm("Hello, how are you?")
print("user Input: \n",user_input)

result =call_llm(user_input)
print("*****Ai Response****")
print(result)


#git config --global user.name "Your Name"
#git config --global user.email "your-email@example.com"