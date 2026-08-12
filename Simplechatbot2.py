#create a simple chatbot using python
class SimpleChatBot:
    def __init__(self):
        self.name = "ChatBot"
        
    #Convert the user message to lowercase and remove leading/trailing spaces
    def respond(self, message):
        message = message.strip().lower()

       #greeting message
        if message in ["hi", "hello", "hey"]:
            return "Hello! Nice to talk with you."

       #ask how chatbot is doing
        elif message == "how are you":
            return "I am fine. Thanks for asking!"

        #Ask chatbot's name
        elif message == "what is your name":
            return f"My name is {self.name}."

        #ask what chatbot can do
        elif message == "what can you do":
            return "I can reply to simple messages."

        #goodbye message
        elif message in ["bye", "exit", "quit"]:
            return "Goodbye! Have a nice day."

        #Unknown question
        else:
            return "Sorry, I do not understand that."

#Create chatbot object
bot = SimpleChatBot()

print("ChatBot: Hello! Type 'bye' to exit.")

#Start conversation
while True:

    #Take input from user
    user_message = input("You: ")

    #Get chatbot response
    reply = bot.respond(user_message)
    print("ChatBot:", reply)

    #Stop the chatbot when user says bye, exit or quit
    if user_message.strip().lower() in ["bye", "exit", "quit"]:
        break