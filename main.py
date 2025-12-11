import json

with open("webhook_payload.json") as payload:
    data = json.load(payload)

print(data["email_body"])