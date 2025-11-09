from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()
openai_key = os.getenv("openai_key")

client = OpenAI(api_key=openai_key)

def chat_with_gpt(prompt, conversation_history):
    messages = [
        {"role": "system", "content": "Previous messages:"},
        *conversation_history,
    ]
    messages.append({"role": "user", "content": prompt})
    
    response = client.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=messages
    )
    return response.choices[0].message.content.strip()

if __name__ == "__main__":
    conversation_history = []
    while True:
        user_input = input("You: ").lower()
        if user_input in ["quit", "exit", "bye"]:
            break
        response = chat_with_gpt(user_input, conversation_history)
        print("Chatbot: ", response)
        conversation_history.append({"role": "user", "content": user_input})
        conversation_history.append({"role": "system", "content": response})
