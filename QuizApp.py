print("Welcome to the Quiz App")
print("What is your name?")
name = input(">")
print("Hello, " + name)
print("Let's get started!")

score = 0

print("How many days are in a week? ")
answer_one = input(">")
if answer_one == "7":
    score += 1
print("What animal is known as the King of the Jungle? ")
answer_two = input(">").lower()
if answer_two == "lion":
    score += 1
print("Which planet do we live on? ")
answer_three = input(">").lower()
if answer_three == "earth":
    score += 1

print("What do bees make? ")
answer_four = input(">")
if answer_four == "honey":
    score += 1

print("Your Score: ", score)