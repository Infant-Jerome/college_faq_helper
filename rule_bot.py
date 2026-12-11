
print("Bot: Hello! How can I help you?")

while True:
    question = input("You: ").lower()

    if question == "bye":
        print("Bot: Goodbye!")
        break

    elif "library" in question:
        print("Bot: The library is open 8:30 AM to 6:00 PM, Monday to Saturday.")

    elif "bus" in question:
        print("Bot: Apply for a bus pass at the transport office.")

    else:
        print("Bot: Sorry, I don't understand your question.")
