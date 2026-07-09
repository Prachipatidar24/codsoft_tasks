def simple_chatbot():
    print("Hello! I am your chatbot. Type 'exit' to quit.")
    while True:
        user_input = input("You: ").lower()
        if user_input == 'exit':
            print("Goodbye!")
            break
        elif 'hello' in user_input or 'hi' in user_input:
            print("Chatbot: Hello! How can I assist you today?")
        elif 'how are you' in user_input:
            print("Chatbot: I'm a program, so I don't have feelings, but I'm here to help!")
        elif 'name' in user_input:
            print("Chatbot: I am a simple chatbot created to demonstrate basic conversation flow.")
        elif 'bye' in user_input:
            print("Chatbot: Goodbye! Have a great day!")
            break
        else:
            print("Chatbot: Sorry, I didn't understand that. Can you please rephrase?")
simple_chatbot()