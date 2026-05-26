import time

print("--- Welcome to the Smart Chatbot ---")
name = input("Hello! What is your name? ")
print(f"Nice to meet you, {name}!")

while True:
    user_input = input(f"{name}: ").lower()

    if user_input in ["bye", "exit", "quit", "goodbye"]:
        print("Chatbot: Goodbye! Have a great day.")
        break
    
    if "how are you" in user_input or "how's it going" in user_input:
        print("Chatbot: I am doing great, thank you for asking!")
    
    elif "time" in user_input:
        current_time = time.strftime("%H:%M:%S")
        print(f"Chatbot: The current time is {current_time}.")
    
    elif "ai" in user_input or "artificial intelligence" in user_input:
        print("Chatbot: AI is the future, and you are learning it right now!")
    
    elif "your name" in user_input or "who are you" in user_input:
        print("Chatbot: My name is GapBot, your first Python project!")
    
    else:
        print("Chatbot: I'm sorry, I don't understand that yet. Can you ask something else?")

print("\nProgram terminated.")
