print("Simple College Chatbot")
print("Type bye to exit")

while True:
    user_input = input("You: ").lower()

    if "hello" in user_input or "hi" in user_input:
        print("Bot: Hi!, How are you?")
    elif "fees" in user_input:
        print("Bot: Please contact the office!")
    elif "course" in user_input:
        print("Bot: We offer AD courses")
    elif "your name" in user_input:
        print("Bot: I am a Kuttumani, a simple college chatbot.")
    elif "help" in user_input:
        print("Bot: You can ask about fees, courses, or say hello!")
    elif "thanks" in user_input or "thank you" in user_input:
        print("Bot: You're welcome!")
    elif "weather" in user_input:  
        print("Bot: I can't check the weather, but I hope it's nice!")
    elif "time" in user_input:
        print("Bot: I don't have a clock, but it's always a good time to learn!")   
    elif "joke" in user_input:
        print("Bot: Why did the computer go to the doctor? Because it had a virus!")
    elif "date" in user_input:
        print("Bot: I don't have a calendar, but I hope you're having a great day!")
    elif "hobby" in user_input:
        print("Bot: I enjoy chatting with you!")
    elif "mood" in user_input:
        print("Bot: I'm just a bot, but I'm here to help!")
    elif "your college" in user_input:
        print("Bot: I'm a chatbot of Jyothi engineering college.")
    elif "courses offered" in user_input:
        print("Bot: We offer AI and Data science, Computer science, Cyber Security and many more courses.")
    elif "bye" in user_input:
        print("Bot: GoodBye!")
        break
    else:
        print("Bot: Sorry, I don't understand!")