print("Simple College Chatbot")
print("Type bye to exit")


while True:
    user_input = input("You: ").lower()

    if user_input == "hello" or user_input == "hi":
        print("Bot: Hi!,How are you?")
    elif user_input == "fees":
        print("Bot: Please contact the office!")
    elif user_input == "course":
        print("Bot : we offer AI and Data science Courses")
    elif user_input == "bye":
        print("GoodBye!")
        break
    else:
        print("Sorry, I don't understand!")