print("Hello and welcome to my trivia game, in this game you will be asked questions about The Lord of the Rings.")
print("when asked a question just put in the answer and thats about it!")
print("   ")
print("Happy playing!")
print("   ")

score = 0

print("question #1 Who was the evil person before Sauron?")
response = input("your answer: ").lower()
answer = "morgoth"
if  answer in response:
    print("Correct!")
    score += 1
else:
    print(f"Wrong. the correct answer was {answer}")
  

print("   ")

print("question #2 Who/What killed Gandalf?")
answer = "balrog"
response = input("your answer: ").lower()
if answer in response:
    print("Correct!")
    score += 1
else:
        print(f"Wrong. the correct answer was {answer}")
       
print("   ")

print("question #3 Where do the hobbits live?")
response = input("your answer: ").lower()
answer = "shire"
if answer in response:
    print("Correct!")
    score += 1
else:
    print(f"wrong. the correct answer was {answer}.")

print("   ")

print("question #4 What was Gollum's original name?")
response = input("your answer: ").lower()
answer = "smeagol"
if answer in response:
    print("Correct!")
    score += 1
else:
    print(f"wrong. the correct answer was {answer}.")

print("   ")

print("question #5 Legolas and Gimli kept score of what during battles?")
response = input("your answer: ").lower()
answers = ["kills", "kill", "killed"]
if any(word in response for word in answers):
    print("Correct!")
    score += 1
else:
    print("wrong. the correct answer was kills.")

print("   ")

print("question #6 how many rings were there for men?")
response = input("your answer: ").lower()
answers = ["9", "nine"]
if any(word in response for word in answers):
    print("Correct!")
    score += 1
else:
    print(f"wrong. the correct answer was {answer}.")

print("   ")

print("question #7 What type of game did Bilbo Baggins and Gollum play in The Hobbit?")
response = input("your answer: ").lower()
answers = ["riddle", "riddles"]
if any(word in response for word in answers):
    print("Correct!")
    score += 1
else:
    print("wrong. the correct answer was a riddle game.")

print("   ")

print("question #8 who was Frodo's best friend and companion?")
response = input("your answer: ").lower()
answers = ["sam", "samwise", "samwise gamgee", "gamgee"]
if any(word in response for word in answers):
    print("Correct!")
    score += 1
else:
    print(f"wrong. the correct answer was {answer}.")

print("   ")

print("question #9 name one of the three early branches of hobbits.")
response = input("your answer: ").lower()
answers = ["harfoots", "stoors", "fallohides"]
if any(word in response for word in answers):
    print("Correct!")
    score += 1
else:
    print(f"wrong. the correct answer was {answers}.")

print("   ")

print("question #10 what was the prized metal ore discovered and mainly used by dwarves?")
response = input("your answer: ").lower()
answer = "mithril"
if answer in response:
    print("Correct!")
    score += 1
else:
    print(f"wrong. the correct answer was {answer}.")

print("   ")
print("The game is over")
print(f"your score was {score}/10.")
