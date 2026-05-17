import random
import re

# Knowledge base (intents)
responses = {
    "greeting": {
        "patterns": ["hello", "hi", "hey", "good morning", "good evening", "good afternoon"],
        "responses": ["Hello! 👋", "Hi there! 😊", "Hey! How can I help you?"]
    },

    "how_are_you": {
        "patterns": ["how are you", "how you doing", "how is it going"],
        "responses": ["I'm doing great! 😊", "I'm fine, thanks for asking!", "All good here!"]
    },

    "name": {
        "patterns": ["what is your name", "who are you", "your name"],
        "responses": ["I'm your AI chatbot 🤖", "You can call me ChatBot AI!"]
    },

    "help": {
        "patterns": ["help", "can you help me", "support"],
        "responses": ["Sure! Ask me anything 😊", "I'm here to assist you!"]
    },

    "bye": {
        "patterns": ["bye", "goodbye", "see you", "exit"],
        "responses": ["Goodbye! 👋", "See you later!", "Take care!"]
    }
}

# Function to detect intent
def get_response(user_input):
    user_input = user_input.lower()

    for intent, data in responses.items():
        for pattern in data["patterns"]:
            if re.search(pattern, user_input):
                return random.choice(data["responses"]), intent

    return "I'm not sure I understand 🤔 Can you rephrase?", None


print("🤖 AI Chatbot (Professional Version)")
print("Type 'bye' to exit.\n")

while True:
    user = input("You: ")

    reply, intent = get_response(user)

    print("Bot:", reply)

    if intent == "bye":
        break