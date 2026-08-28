"""Demo: respond to a few canned messages."""
from chatbot import respond

if __name__ == "__main__":
    for msg in ["Hello there", "what's your name?", "how's the weather?", "see you"]:
        print(f"you> {msg}")
        print(f"bot> {respond(msg)}")
