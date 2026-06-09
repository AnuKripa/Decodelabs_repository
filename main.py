def chatbot():
    print("🤖 Chatbot: Hello! I am your rule-based AI chatbot.")
    print("Type 'bye' or 'exit' to stop.\n")

    responses = {
        "hello": "Hi there! How can I help you?",
        "hi": "Hello! Nice to meet you.",
        "how are you": "I am fine. Thank you for asking!",
        "what is your name": "I am a simple rule-based AI chatbot.",
        "what is ai": "AI means Artificial Intelligence. It helps machines act smart.",
        "help": "You can ask me: hello, how are you, what is ai, your name, bye."
    }

    while True:
        user_input = input("You: ").lower().strip()

        if user_input in ["bye", "exit", "quit"]:
            print("🤖 Chatbot: Goodbye! Have a nice day.")
            break

        elif user_input in responses:
            print("🤖 Chatbot:", responses[user_input])

        else:
            print("🤖 Chatbot: Sorry, I do not understand. Try asking something simple.")

chatbot()