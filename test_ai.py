import os
from dotenv import load_dotenv
from openai import OpenAI

#Loading key
load_dotenv()

#Setting up connection
client = OpenAI(
    api_key=os.getenv("GROQ_API_KEY"),
    base_url="https://api.groq.com/openai/v1"
)

#Sending the message
response = client.chat.completions.create(
    model = "llama-3.3-70b-versatile",
    messages=[
        {"role": "user" , "content": "Recommend 3 songs"}
    ],
)
print(response.choices[0].message.content)

