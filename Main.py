# greet the user
print("Hello! I am AI Bot. What's your name? : ")

#get user input
name = input()

#respond to user name
print(f"Nice to meet you, {name}!")

#ask a question
print("How are you feeling today? (good/bad) : ")
mood = input().lower()

#use conditional statements yo respon ase don input
if mood == "good":
    print("I'm glad to hear that!")
elif mood == "bad":
    print("I'm sorry to hear that feel better soon.")
else:
    print("I see. Sometimes it's hard to put feelings into words.")

#end the conversation
print(f"It was nice chatting with you {name}. Goodbye!")