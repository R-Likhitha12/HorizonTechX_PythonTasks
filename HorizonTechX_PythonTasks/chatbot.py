def chatbot():
    print("=" * 40)
    print("      WELCOME TO BASIC CHATBOT")
    print("=" * 40)
    print("Type 'bye' to exit the chatbot.\n")

    while True:
        user = input("You: ").strip().lower()

        if user == "hello":
            print("Bot: Hi! How can I help you today?")

        elif user == "hi":
            print("Bot: Hello! Nice to meet you.")

        elif user == "how are you":
            print("Bot: I'm fine, thank you! How are you?")

        elif user == "what is your name":
            print("Bot: My name is HorizonBot.")

        elif user == "who created you":
            print("Bot: I was created using Python for the Horizon TechX internship.")

        elif user == "bye":
            print("Bot: Goodbye! Have a great day.")
            break

        else:
            print("Bot: Sorry, I don't understand that. Please try another question.")

# Run the chatbot
chatbot()