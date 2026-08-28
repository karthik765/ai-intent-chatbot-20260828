"""Intent-based chatbot."""
import random

INTENTS = {
    "greeting": (["hi", "hello", "hey", "good morning"],
                 ["Hello!", "Hey there!", "Hi, how can I help?"]),
    "name": (["your name", "who are you"], ["I'm HermesBot, a friendly demo chatbot."]),
    "weather": (["weather", "rain", "temperature"],
                ["I can't check live weather, but it's always sunny in here!"]),
    "time": (["time", "clock"], ["I don't have a watch, sorry!"]),
    "bye": (["bye", "goodbye", "see you"], ["Goodbye!", "See you soon!"]),
}

def respond(text: str) -> str:
    t = text.lower()
    for intent, (keys, replies) in INTENTS.items():
        if any(k in t for k in keys):
            return random.choice(replies)
    return "I didn't catch that. Try asking about the weather or my name."

def chat():
    print("Chatbot ready. Type 'bye' to exit.")
    while True:
        user = input("you> ")
        if user.lower() in ("quit", "exit"):
            break
        print("bot>", respond(user))
