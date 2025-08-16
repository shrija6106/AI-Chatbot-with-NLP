# chatbot_task3_realworld.py
import spacy
import random
import string
import datetime
from colorama import Fore, Style, init

# Initialize Colorama
init(autoreset=True)

# Load spaCy English model
nlp = spacy.load("en_core_web_sm")

# Predefined responses
responses = {
    "greeting": [
        "Hello! How can I assist you today?",
        "Hi there! Need any help?",
        "Hey! How’s your day going?"
    ],
    "goodbye": [
        "Goodbye! Have a great day!",
        "See you later!",
        "Bye! Take care."
    ],
    "who_are_you": [
        "I’m your AI chatbot, built to make your life easier.",
        "I'm a virtual assistant powered by Python and spaCy.",
        "Just a friendly chatbot here to help!"
    ],
    "default": [
        "Hmm, that's interesting. Can you tell me more?",
        "I’m not sure about that, but I’d love to learn!",
        "Can you rephrase that?"
    ]
}

# Detect intent from message
def detect_intent(user_input):
    text = user_input.lower()

    # Greetings
    if any(word in text for word in ["hi", "hello", "hey"]):
        return "greeting"
    # Farewell
    elif any(word in text for word in ["bye", "goodbye", "see you"]):
        return "goodbye"
    # Who are you
    elif "who are you" in text:
        return "who_are_you"
    # Time
    elif "time" in text:
        return "time"
    # Date
    elif "date" in text or "day" in text:
        return "date"
    # Location-related
    elif "where is" in text:
        return "location"
    else:
        return "default"

# Handle responses
def get_response(intent, user_input):
    if intent in responses:
        return random.choice(responses[intent])
    elif intent == "time":
        now = datetime.datetime.now().strftime("%H:%M:%S")
        return f"The current time is {now}."
    elif intent == "date":
        today = datetime.datetime.now().strftime("%A, %d %B %Y")
        return f"Today is {today}."
    elif intent == "location":
        doc = nlp(user_input)
        places = [ent.text for ent in doc.ents if ent.label_ == "GPE"]
        if places:
            return f"{places[0]} is a wonderful place! I recommend checking it on Google Maps."
        else:
            return "Can you tell me the place name again?"
    else:
        return random.choice(responses["default"])

# Chatbot main function
def chatbot():
    print(Fore.CYAN + Style.BRIGHT + "\n🤖 AI Chatbot with Real-World Knowledge (spaCy NLP)")
    print(Fore.YELLOW + "Type 'exit' to end the chat.\n")

    while True:
        user_input = input(Fore.GREEN + "You: " + Style.RESET_ALL)
        if user_input.lower() == "exit":
            print(Fore.MAGENTA + "Chatbot: " + random.choice(responses["goodbye"]))
            break

        intent = detect_intent(user_input)
        bot_response = get_response(intent, user_input)
        print(Fore.MAGENTA + "Chatbot: " + bot_response)

if __name__ == "__main__":
    chatbot()
