#Program -1 basic program to print hello world
print("Hello World") 


#program-2 Concept: Variables 
#Creating a variables:
name = "Mamatha" #String 
age = 19 #Integer
cgpa = 9.23 #Float
is_student = True #Boolean

#Printing the variables:
print("Name:", name)
print("Age:", age)
print("CGPA:", cgpa)
print("Is Student:", is_student)

#program-3 input() without storing a value in a variable
input("What's your name? ")
print("Hello, " )

#program-4 input() with storing a value in a variable
name = input("What's your name? ")
print("Hello, " + name)

#program-5 Accepting Multiple User inputs
name = input("Enter your name: ")
age = int(input("Enter your age: "))
college = input("Enter your college name: ")
print(" My Name:", name)
print(" My Age:", age)
print(" My College:", college)

#Variables -  A variable is a nomed reference of a value stored in the memory. It is used to store data that can be used later in the program. In Python, variables are created when you assign a value to them. The variable name can be any valid identifier, and it can hold different types of data such as strings, integers, floats, and booleans.   


score = 50

print("Original Score:", score)

score = 90

print("Updated Score:", score)



name = input("Enter your name: ")

name = "Mamatha"

print("Name:", name)


# CASE SENSITIVITY


name = "David"
Name = "Mamatha"
NAME = "John"

print(name)
print(Name)
print(NAME)

# -----------------------------------------------------
#  INTRODUCTION TO DATA TYPES - it Defines the  type of value that a variable can hold. Python has several built-in data types
# -----------------------------------------------------

name = "Mamatha"
age = 19
cgpa = 9.23
is_student = True

print(type(name))
print(type(age))
print(type(cgpa))
print(type(is_student))
