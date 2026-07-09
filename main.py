def chatbot_response(user_choice):
    user_choice = user_choice.lower()

    if "hello" or "hi" or "hey" in user_choice:
        return "Hello! How can I help you today?"
    
    elif "how are you" in user_choice:
        return "I'm doing great, Thanks for asking."
    
    elif "your name" in user_choice:
        return "I'm a simpler version of Iris, can also be known as mini-ris if you may hahahahaha."
    
    elif "bye" in user_choice:
        return "Goodbye, have a nice day ahead Mandeep."
    
    else:
        return "Sorry, this is too advanced for me, you mayy ask my older sister though, she might be able to help you with this query more appropriately."
    
print("=====Welcome to Mini-Ris=====\n======Younger sister of Iris======")
print("Chatbot: Hello! Type something(Not too advance tho, I'm kinda clumsy😪)\n[Type 'bye' to exit]")

while(True):
    user = input("You: ")
    response = chatbot_response(user)
    print(f"Chatbot: {response}")

    if "bye" in user.lower():
        break