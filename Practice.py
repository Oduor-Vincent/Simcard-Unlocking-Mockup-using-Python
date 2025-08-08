print ("Hello world")
print ("   /|")
print ("  / |")
print (" /  |")
print ("/___|")

# Variables and Data Types
name = "Vincent"
age = "23"
school = "Technical University of Kenya"
print (f"My name is " + name + ".","I am " + age + "years old. " "I study at " + school + ".")

# Working with strings
print ("Name\nAge\nHeight")
print ("Name\\Age\\Height")
print ("Name\"Age\"Height")

name = "vincent oduor"
print (name.upper().islower())
print (name.lower().islower())

#Indexing
print (name[-1])
print (name.index("or"))
print (name.replace("vincent","Vincent"))

#Converting numbers into strings
age = 19
print (age, "years old.")

import math
print (round(9.55890393))

#Getting input from users building a simple calculator
#num1 = float(input("Enter a number: "))
#num2 = float(input("Enter another number: "))
#result = num1 + num2
#print (result)

#Mad LIbs Game
#Lists [] are mutable that is, can be changed
fruits = ["banana","apple","avocado","cherry"]
fruits[1] = "guava"
print (fruits[1])

#List functions; extend,remove, sort, append, clear, pop, reverse,
ages = ["12","23","19","45","19"]
friends = ["Juma","Alex","Mike","Arnold"]
friends.remove("Alex")
print (friends.index("Arnold"))

def say_hi(name):
    print ("Hello " + name + "!")
say_hi("Mike")
say_hi("James")

score = float(input("Enter the score: "))
score.__round__(1)
if score <= 100:
    if score >= 90:
        print ("Excellent")
    elif score >= 80:
        print ("Good")
    elif score >= 70:
        print ("Good")
    else:
        print ("Needs Improvement")
else:
    print ("Invalid input! Please put correct score.")

#Return statement
#def cube (num):
   # return num * num * num
#cube (3)
#print(cube)

#If statement
#def max_num (num1,num2,num3):
   # if num1 >= num2 and num1 >= num3:
     #   return num1
   # elif num2 >= num1 and num2 >= num1:
        #return num2
   #else:
    #    return num3

#print (max_num(300,40,50000))

#Building a better calculator
num1 = float(input("Enter a number: "))
num2 = float(input("Enter another number: "))

operation = input("Choose an operation(ADD,SUB,MUL,DIV,POWER): ").upper()
if operation == "ADD":
    result = num1 + num2

elif operation == "SUB":
    result = num1 - num2

elif operation == "MUL":
    result = num1 * num2

elif operation == "DIV":
    result = num1 // num2

elif operation == "POWER":
    result = num1 ** num2

else:
    print ("Invalid input!")
print ("Result:",result)

#Dictionaries
days_full_names = {
    "SUN" : "SUNDAY",
    "MON" : "MONDAY",
    "TUE" : "TUESDAY",
    "WED" : "WEDNESDAY",
    "THUR" : "THURSADY",
    "FRI" : "FRIDAY",
    "SAT" : "SATURDAY"
}
print (days_full_names.get("WED"))

#While Loop
i = 0
while i <= 10:
    print (i)
    i += 1
print ("Done with loop")

#Real life examples of loops
user_input = input ("Say something: ")
while user_input != "Bye":
    user_input = input ("Say something: ")

#Another real life example on loops (while true)
while True:
    password = input("Enter password: ")
    if password == "#Vingamer9157":
        print ("Access granted!")
        break
    else:
        print("Wrong Password! Try again: ")

#Number guessing game
secret_number = "3"
guess = input("Guess the number: ")

while guess != secret_number:
    guess = input(" Try again! ")

while True:
    secret_number = "9157"
    guess = input("Guess the number: ")
    if guess == secret_number:
        print ("Bravo! You guessed correctly! ")
        break
    else:
        print ("You are wrong, try agin! ")




