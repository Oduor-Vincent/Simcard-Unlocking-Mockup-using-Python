#for loop
#range in loop
for number in range(1):
    print (number)

friends = ["Antony","Max","James","Arnold","Christopher"]
for friend in friends:
    print (friend)

for num in range(1,20):
    print (num)

for numbers in range (0,12):
    if numbers % 2 == 0:
        print (numbers,"is even")
    else:
        print(numbers,"is odd")

#Tech Savvy Exam on for loop
Numbers = [10,25,30,45,50,66,13,44,67]
for Number in Numbers:
    if Number < 50 :
        print (Number)


for letter in "Vincent Oduor":
    print (letter)


#2D Loops and nested for loop
number_grid =[
    [1,2,3],
    [4,5,6],
    [7,8,9],
    [10,11,12],
]
print (number_grid[3][2])

for row in number_grid:
    for col in row:
        print (col)