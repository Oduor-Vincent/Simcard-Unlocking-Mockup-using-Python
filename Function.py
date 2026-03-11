def greet(name):
    print ("Hello, ", name)

greet("Vincent")
greet("Alex")
greet("Max")

print ("Hello, Vincent")
print ("Hello, Alex")
print ("Hello, Max")

def add_numbers(a,b):
    return a/b

answer = add_numbers(1,4)
print (answer)

results = add_numbers(123,123)
print (results)

#Building a simple translator

def translate(phrase):
    translation = ""
    for letter in phrase:
        if letter in "AEIOUaeiou":
            translation = translation + "g"
        else:
            translation = translation + letter
    return translation

print (translate(input("Enter a phrase: ")))

employee_file = open("Vincent_Oduor_Python_Assignment_Series.pdf","r")

print (employee_file.read())