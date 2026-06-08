# Rule based AI python Chatbot

import datetime
import time

name = input("Welcome : Enter your name : ")
presentHour = datetime.datetime.now().hour

if 5 <= presentHour <= 11:
    print("Good Morning: ", name)

elif 11 <= presentHour <= 17:
    print("Good Afternoon: ", name)

elif 17 <= presentHour <= 20:
    print("Good Evening: ", name)

else:
    print("Good Night: ", name)

print("Nameste! Welcome to Your Chatbot ")
print("You can ask me basic question, Type 'bye' to exit from the bot")

# Chatbot memory Creation {Dictionary of responses}

responses = {
    "hello": "Hi, welcome. How can I help you?",
    "how are you": "I am very fine. Thank you",
    "who are you": "I am a smart AI Chatbot",
    "motivate me": "Keep going. Every bug in your project makes you a better developer",
    "happy": "Great to hear that",
    "function":"Function is a block of reusable code that performs a specific task.",
    "sad":"Don't worry about that I'am with you"
}

# Methods/ Functions to get responses of chatbot

def getResponseBot(userQuestion):
    userQuestion = userQuestion.lower()
    for eachkey in responses:
        if eachkey in userQuestion:
            return responses[eachkey]
    return "I am not able to tell that yet. I well learn that soon."

# Take user input

while True:
    userInput = input("Please ask your questions: ")
    reply = getResponseBot(userInput)
    print("Bot Response: ", reply)

    if "bye" in userInput.lower():
        break
    time.sleep(2)
