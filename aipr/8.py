
chat = {
    "hello": "Hello! How can I help you?",
    "how are you": "I'm fine. How are you?",
    "bye": "Goodbye!"
}

def parse_input(text):
    if "hello" in text:
        return "hello"
    elif "how are you" in text:
        return "how are you"
    elif "bye" in text:
        return "bye"

while True:
    user = input("You: ").lower().strip()
    key = parse_input(user)

    if key in chat:
        print("Bot:", chat[key])
        if key == "bye":
            break
    else:
        print("Bot: Sorry, I don't understand that.")
