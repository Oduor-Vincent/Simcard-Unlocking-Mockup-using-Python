#Who invented python? Guido van Rossum
#Why Python? free, easy to use, understand,
#Python is an interpreter
#Data Types
     #Numeric (int, float)
     # Textual data (strings)
     # Boolaen (True or False)
     # Sequences (Lists, Tuples)
     # Dictionary

month_fullnames = {
    "JAN" : "JANUARY",
    "FEB" : "FEBRUARY",
    "MAR" : "MARCH"
}
print (month_fullnames.get("MAR"))

# Variables - are containers for storing data
age = 19
name = "Vincent"

#Rules for assigning variables

# Operators
# Arithmetic operators; +,-,*,/,//,**,%
5%2
# Comparison operators; =, <, >, <=, >=
# Logical operators;
# Assignment operators; ==, +=, -=, /=,
#Condiotional statements; if , else, elif
male = 1
female = 2
child = 3

if male:
    print ("Yes")
elif female:
    print ("No")
else:
    print ("Neither")
# Loops
# for loop and

friends = ["Antony","Mark","James","Andrew"]
for friend in friends:
    print (friend)

# while loop  - repeats a block of code as long as the condition true
count = 1
while count < 5:
    print (count)
    count += 1