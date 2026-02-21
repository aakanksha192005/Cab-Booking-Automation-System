import json
import random

def load_data(file_path="data.json"):
    with open(file_path, "r") as f:
        return json.load(f)

def get_response(intents, tag, pickup="", drop=""):
    for intent in intents["queries"]:
        if intent["tag"] == tag:
            response = random.choice(intent["responses"])
            if "{pickup}" in response or "{drop}" in response:
                response = response.replace("{pickup}", pickup).replace("{drop}", drop)
            return response
    return "Sorry, I didn't understand that."

def match_data(intents, user_input):
    user_input = user_input.lower()
    for intent in intents["queries"]:
        for pattern in intent["patterns"]:
            if pattern.lower() in user_input:
                return intent["tag"]
    return None
