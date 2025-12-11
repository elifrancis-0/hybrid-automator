import json
from multiprocessing import Value
import os
from dotenv import load_dotenv
from groq import Groq

prices = {
    "computers": 10
}

with open("webhook_payload.json") as payload:
    data = json.load(payload)
    for word in data["email_body"].split():
        try:
            quantity = int(word)
        except ValueError:
            continue
    index = data["email_body"].split().index(str(quantity))
    item = data["email_body"].split()[index + 1]

ORIGINAL_EMAIL = data["email_body"]
NAME = data["sender_name"]
PRICE = quantity * prices[item]
SYSTEM_PROMPT = f"You are a helpful sales assistant. Write a polite email reply to {NAME}. They asked: '{ORIGINAL_EMAIL}' Tell them the estimated price is ${PRICE}. Ask if they would like to schedule a call."
USER_PROMPT = "Generate email in text format."

load_dotenv()

client = Groq()
completion = client.chat.completions.create(
    model="qwen/qwen3-32b",
    messages=[
        {
            "role": "system",
            "content": SYSTEM_PROMPT
        },
        {
            "role": "user",
            "content": USER_PROMPT
        }
    ],
    temperature=0.7,
    top_p=0.8
)

response = completion.choices[0].message.content

reply_email = response.split("</think>")[1].strip()

print(reply_email)

with open("reply_email.md", "w") as reply:
    reply.write(reply_email)
