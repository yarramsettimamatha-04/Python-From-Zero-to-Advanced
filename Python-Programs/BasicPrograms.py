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

# ============================================================
#              ALL BUILT-IN DATA TYPES IN PYTHON
# ============================================================

# 1. NUMERIC DATA TYPES

# Integer
a = 100

# Float
b = 25.5

# Complex
c = 10 + 5j


# 2. BOOLEAN DATA TYPE

is_student = True


# 3. STRING DATA TYPE

name = "Mamatha"


# 4. SEQUENCE DATA TYPES

# List (Ordered, Mutable, Allows Duplicates)
my_list = [10, 20, 30, 20]

# Tuple (Ordered, Immutable, Allows Duplicates)
my_tuple = (10, 20, 30, 20)

# Range
my_range = range(1, 6)


# 5. SET DATA TYPES

# Set (Unordered, Mutable, No Duplicates)
my_set = {10, 20, 30, 20}

 
# 6. MAPPING DATA TYPE

# Dictionary (Key-Value Pairs)
my_dict = {
    "name": "Mamatha",
    "age": 19,
    "course": "Python"
}


# 7. NONE DATA TYPE

my_value = None



#Python provides the built-in type() function to identify the data type of a value

# ============================================================
#                  DISPLAYING ALL DATA TYPES
# ============================================================

print("INTEGER:", a, type(a))
print("FLOAT:", b, type(b))
print("COMPLEX:", c, type(c))

print("BOOLEAN:", is_student, type(is_student))

print("STRING:", name, type(name))

print("LIST:", my_list, type(my_list))
print("TUPLE:", my_tuple, type(my_tuple))
print("RANGE:", my_range, type(my_range))

print("SET:", my_set, type(my_set))

print("DICTIONARY:", my_dict, type(my_dict))

print("NONE:", my_value, type(my_value))


 

# =====================================================
# TYPE CONVERSION IN PYTHON
# 1. Implicit Type Conversion
# 2. Explicit Type Conversion
# =====================================================


# -----------------------------------------------------
# 1. IMPLICIT TYPE CONVERSION
# -----------------------------------------------------

# Implicit Type Conversion:
# Python automatically converts one data type into another
# during certain operations.

print("----- IMPLICIT TYPE CONVERSION -----")

a = 10       # Integer
b = 2.5      # Float

result = a + b

print("Integer Value:", a)
print("Float Value:", b)
print("Result:", result)
print("Result Data Type:", type(result))


# -----------------------------------------------------
# 2. EXPLICIT TYPE CONVERSION
# -----------------------------------------------------

# Explicit Type Conversion:
# We manually convert a value from one data type
# into another using built-in functions.

print("\n----- EXPLICIT TYPE CONVERSION -----")


# String to Integer

number = "25"

converted_number = int(number)

print("String to Integer:", converted_number)
print("Data Type:", type(converted_number))


# String to Float

cgpa = "9.23"

converted_cgpa = float(cgpa)

print("String to Float:", converted_cgpa)
print("Data Type:", type(converted_cgpa))


# Integer to String

marks = 95

converted_marks = str(marks)

print("Integer to String:", converted_marks)
print("Data Type:", type(converted_marks))


# Integer to Boolean

value = 1

converted_value = bool(value)

print("Integer to Boolean:", converted_value)
print("Data Type:", type(converted_value))
#User Input Using input()
#Python provides the input() function to receive information from users.
#Important: The input() function returns the entered value as a string, even if the user enters a number.
# -----------------------------------------------------
# 3. PRACTICAL EXAMPLE: USER INPUT
# -----------------------------------------------------

print("\n----- USER INPUT WITH TYPE CONVERSION -----")

age = int(input("Enter your age: "))

print("Your age after 5 years:", age + 5)
print("Data Type:", type(age))
