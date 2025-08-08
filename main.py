print("hello i am your AI BOT what is your name?")
name=input()
print(f"nice to meet you {name}")
mood=input("how aru felling today good or bad")
if mood=="good":
    print("nice to see you in a good mood today")
elif mood=="bad":
    print("i am sorry to know you are in a bad mood")
else:
    print(f"{name} is in a {mood}")