
import time

print("QUIZ GAME - By Taha")
print("starting game.")
time.sleep(2)
print("starting game..")
time.sleep(2)
print("starting game...")

list_questions = [
    "Q1) Which planet has the most moons?",
    "Q2) What is the smallest prime number?",
    "Q3) Which animal has three hearts?",
    "Q4) What does CPU stand for?",
    "Q5) If 5 machines make 5 toys in 5 minutes, how long will 100 machines take to make 100 toys?"
]

answer_1 = ["A) Earth", "B) Mars", "C) Saturn", "D) Venus"]
answer_2 = ["A) 0", "B) 1", "C) 2", "D) 3"]
answer_3 = ["A) Shark", "B) Octopus", "C) Dolphin", "D) Turtle"]
answer_4 = ["A) Central Processing Unit", "B) Computer Personal Unit", "C) Central Program Utility", "D) Control Processing User"]
answer_5 = ["A) 5 min", "B) 20 mins", "C) 100 mins", "D) 10 mins"]


score = 0 




# QUESTION 1
q1 = list_questions[0]
print("\n" + q1)

for l in answer_1:
    print(l)

data = input("Select Any 1 Option: ").upper()

if data == "A":
    print("Incorrect Option\nCorrect Option C")
elif data == "B":
    print("Incorrect Option\nCorrect Option C")
elif data == "C":
    print("Correct")
    score+=1
elif data == "D":
    print("Incorrect Option\nCorrect Option C")
else:
    print("Invalid Option")


# QUESTION 2
q2 = list_questions[1]
print("\n" + q2)

for l2 in answer_2:
    print(l2)

data2 = input("Select Any 1 Option: ").upper()

if data2 == "A":
    print("Incorrect Option\nCorrect Option C")
elif data2 == "B":
    print("Incorrect Option\nCorrect Option C")
elif data2 == "C":
    print("Correct")
    score+=1
elif data2 == "D":
    print("Incorrect Option\nCorrect Option C")
else:
    print("Invalid Option")


# QUESTION 3
q3 = list_questions[2]
print("\n" + q3)

for l3 in answer_3:
    print(l3)

data3 = input("Select Any 1 Option: ").upper()

if data3 == "A":
    print("Incorrect Option\nCorrect Option B")
elif data3 == "B":
    print("Correct")
    score+=1
elif data3 == "C":
    print("Incorrect Option\nCorrect Option B")
elif data3 == "D":
    print("Incorrect Option\nCorrect Option B")
else:
    print("Invalid Option")


# QUESTION 4
q4 = list_questions[3]
print("\n" + q4)

for l4 in answer_4:
    print(l4)

data4 = input("Select Any 1 Option: ").upper()

if data4 == "A":
    print("Correct")
    score+=1
elif data4 == "B":
    print("Incorrect Option\nCorrect Option A")
elif data4 == "C":
    print("Incorrect Option\nCorrect Option A")
elif data4 == "D":
    print("Incorrect Option\nCorrect Option A")
else:
    print("Invalid Option")


# QUESTION 5
q5 = list_questions[4]
print("\n" + q5)

for l5 in answer_5:
    print(l5)

data5 = input("Select Any 1 Option: ").upper()

if data5 == "A":
    print("Correct")
    score+=1
elif data5 == "B":
    print("Incorrect Option\nCorrect Option A")
elif data5 == "C":
    print("Incorrect Option\nCorrect Option A")
elif data5 == "D":
    print("Incorrect Option\nCorrect Option A")
else:
    print("Invalid Option")

print("\n" + "You WON !!")
print(f"Your Score - {score}")
print("\nQUIZ COMPLETED!")
print("Thanks for Playing!")
print("Created by Taha")
