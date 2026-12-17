chat = {
    "hello":"Hello!, How can I help you today?",
    "how are you?":"I'm Fine, How are you?",
    "bye":"Goodbye!"
}


def input_parse(input):
    if "hello" in input:
        return "hello"
    elif "how are you" in input:
        return "how are you?"
    elif "bye" in input:
        return "bye"

while True:
    user_input = input("Enter : ").lower().strip()
    parse = input_parse(user_input)
    try:
        print(chat[parse])
        if parse == 'bye':
            break
        else:
            continue

    except KeyError:
        print("Sorry, I don't understand that.")
