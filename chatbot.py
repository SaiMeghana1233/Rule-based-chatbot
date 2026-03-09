import datetime

# Small knowledge base
knowledge_base = {
    "ai": "Artificial Intelligence is the simulation of human intelligence by machines.",
    "ml": "Machine Learning is a subset of AI that allows computers to learn from data.",
    "python": "Python is a popular programming language used for AI, web development, and data science."
}

# Function to log conversation
def log_chat(user, bot):
    with open("chat_history.txt", "a") as file:
        time = datetime.datetime.now()
        file.write(f"{time} User: {user}\n")
        file.write(f"{time} Bot: {bot}\n")

print("Chatbot started (type 'exit' to stop)")

while True:
    user_input = input("You: ").lower()

    if user_input in ["hi", "hello", "hey"]:
        bot_reply = "Hello! How can I help you?"

    elif "help" in user_input:
        bot_reply = "You can ask me about AI, ML, or Python."

    elif user_input == "how are you":
        bot_reply = "I'm just a chatbot, but I'm doing great!"

    elif user_input in knowledge_base:
        bot_reply = knowledge_base[user_input]

    elif user_input == "exit":
        bot_reply = "Goodbye!"
        print("Bot:", bot_reply)
        log_chat(user_input, bot_reply)
        break

    else:
        bot_reply = "Sorry, I didn't understand that."

    print("Bot:", bot_reply)
    log_chat(user_input, bot_reply)