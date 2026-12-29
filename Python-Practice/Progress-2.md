# Variables in Python
What is Variables?
A variable is a named reference used to store and acess a value.It helps to store, access, and manipulate data throughout a program
# Syntax:
variable_name = value
Important: Python does not require us to declare the data type explicitly when creating a variable.
# Rules for Naming Variables
Python follows certain rules when naming variables.
|----------------------------------------|---------------------------------|
|        `Rule`                          |     Example                     |
|----------------------------------------|---------------------------------|
| Must start with a letter or underscore | `name`, `_age`                  |
| Cannot start with a number             | `1name`                         | 
| Can contain letters and numbers        | `student1`                      |
| Cannot contain spaces                  | `student_name`                  |
| Case-sensitive                         | `age` and `Age` are different   |
| Cannot use Python keywords             | `if`, `for`, `class`            |
|----------------------------------------|---------------------------------| 
# What are Keywords ?
Keywords are reserved words in Python that have predefined meanings.
Examples: if, else, for, while, True, False, class, def, return.
  
# Data Types in Python
A data type specifies the type of value that a variable holds.

Python has several built-in data types.
  ![alt text][def]

[def]: {8A74B036-F8E4-4500-942C-03A8F40F5BF0}.png

# Mutable and Immutable Data Types
Mutable: Objects whose contents can be changed after creation.

Examples:
- List
- Dictionary
- Set
Immutable: Objects whose contents cannot be changed after creation.

Examples:
- Integer
- Float
- String
- Tuple
- Boolean

# OPERATORS IN PYTHON

## 1. What are Operators?

Operators are special symbols or keywords used to perform operations on variables and values.

The values on which operators perform operations are called operands.

**Example:**

a = 10
b = 5

result = a + b
print(result)

Output:
15

Here:

- `a` and `b` are operands.
- `+` is an operator.

## 2. Types of Operators in Python

Python provides seven major categories of operators:

1. Arithmetic Operators
2. Comparison Operators
3. Assignment Operators
4. Logical Operators
5. Identity Operators
6. Membership Operators
7. Bitwise Operators

## 3. Arithmetic Operators

Arithmetic operators are used to perform mathematical calculations.

| Operator | Name           | Example  | Result |
| -------- | -------------- | -------- | ------ |
| +        | Addition       | 10 + 5   | 15     |
| -        | Subtraction    | 10 - 5   | 5      |
| *       | Multiplication  | 10 \* 5  | 50     |
| /        | Division       | 10 / 5   | 2.0    |
| //       | Floor Division | 11 // 2  | 5      |
| %        | Modulus        | 11 % 2   | 1      |
| **     | Exponentiation   | 2 ** 3   | 8      |

**Important differences:**

- `/` returns the division result as a float.
- `//` performs floor division and rounds the result down.
- `%` returns the remainder.
- `**` calculates the power of a number.

## 4. Comparison Operators

Comparison operators are used to compare two values.

They return a Boolean result: `True` or `False`.

| Operator | Meaning                  | Example  |
| -------- | ------------------------ | -------- |
| ==       | Equal to                 | 10 == 10 |
| !=       | Not equal to             | 10 != 5  |
| >        | Greater than             | 10 > 5   |
| <        | Less than                | 5 < 10   |
| >=       | Greater than or equal to | 10 >= 10 |
| <=       | Less than or equal to    | 5 <= 10  |

Example:
a = 10
b = 5

print(a == b)
print(a != b)
print(a > b)

Output:

False
True
True

## 5. Assignment Operators

Assignment operators are used to assign values to variables and update their values.

| Operator | Example   | Equivalent Expression |
| -------- | --------- | --------------------- |
| =        | x = 10    | Assign 10 to x        |
| +=       | x += 5    | x = x + 5             |
| -=       | x -= 5    | x = x - 5             |
| *=      | x \*= 5   | x = x \* 5            |
| /=       | x /= 5    | x = x / 5             |
| //=      | x //= 5   | x = x // 5            |
| %=       | x %= 5    | x = x % 5             |
| **=    | x \*\*= 2 | x = x \*\* 2          |

Example:

x = 10
x += 5

print(x)

Output:
15

## 6. Logical Operators

Logical operators are used to combine or reverse conditions.

Python provides three logical operators.

| Operator | Meaning                                | Example        |
| -------- | -------------------------------------- | -------------- |
| and      | True if both conditions are True       | True and False |
| or       | True if at least one condition is True | True or False  |
| not      | Reverses the Boolean result            | not True       |

Example:


age = 20
marks = 85

print(age >= 18 and marks >= 35)
print(age >= 18 or marks < 35)
print(not age >= 18)

Output:


True
True
False
## 7. Identity Operators

Identity operators are used to check whether two variables refer to the same object in memory.

Python provides two identity operators:

- `is`
- `is not`

Example:

a = [10, 20, 30]
b = a
c = [10, 20, 30]

print(a is b)
print(a is c)
print(a is not c)
Output:
True
False
True

**Important:**

- `==` compares values.
- `is` checks object identity.

## 8. Membership Operators

Membership operators are used to check whether a value exists in a sequence or collection.

Python provides two membership operators:

- `in`
- `not in`

Example:

```python
fruits = ["apple", "banana", "mango"]

print("apple" in fruits)
print("orange" not in fruits)
```

Output:

```text
True
True
```

## 9. Bitwise Operators

Bitwise operators perform operations on the binary representation of integers.

| Operator | Name        |
| -------- | ----------- |
| &        | AND         |
| |       | OR          |
| ^        | XOR         |
| ~       | NOT         |
| <<       | Left Shift  |
| >>       | Right Shift |

Example:

```python
a = 5
b = 3

print(a & b)
print(a | b)
print(a ^ b)
print(~a)
print(a << 1)
print(a >> 1)
```

Output:


1
7
6
-6
10
2


## 10. Operator Precedence

Operator precedence determines the order in which Python evaluates operators in an expression.

Example:

```python
result = 10 + 5 * 2

print(result)
```

Output:

```text
20
```

Multiplication is performed before addition.

Parentheses can be used to control the order of evaluation.

```python
result = (10 + 5) * 2

print(result)
```

Output:

```text
30
```

## 11. Applications of Operators

Operators are used in many real-world applications:

1. Arithmetic operators – Calculating total marks and averages.
2. Comparison operators – Checking eligibility and conditions.
3. Assignment operators – Updating scores and counters.
4. Logical operators – Validating multiple conditions.
5. Identity operators – Checking object identity.
6. Membership operators – Searching for elements in collections.
7. Bitwise operators – Performing low-level binary operations.

