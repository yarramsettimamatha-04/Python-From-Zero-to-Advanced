# ============================================================
#                 TYPE CONVERSIONS IN PYTHON
# ============================================================
#
# Type Conversion:
# Changing a value from one data type to another.
#
# This program demonstrates 24 common type conversions.
#
# Main Python Data Types:
#
# 1. int     -> Integer numbers (10, 20, -5)
# 2. float   -> Decimal numbers (10.5, 3.14)
# 3. str     -> Strings ("Hello", "100")
# 4. bool    -> Boolean values (True, False)
# 5. list    -> Ordered, mutable collection [1, 2, 3]
# 6. tuple   -> Ordered, immutable collection (1, 2, 3)
# 7. set     -> Collection of unique elements {1, 2, 3}
# 8. complex -> Complex numbers (2+3j)
#
# ============================================================


# ============================================================
# SECTION 1: INTEGER CONVERSIONS
# ============================================================

print("\n========== INTEGER CONVERSIONS ==========")

a = 10

print("Original Value:", a)
print("Original Type:", type(a))


# 1. INTEGER TO FLOAT
# float() converts an integer into a floating-point number.
# Example: 10 -> 10.0

b = float(a)

print("\n1. Integer to Float")
print("Converted Value:", b)
print("Converted Type:", type(b))


# 2. INTEGER TO STRING
# str() converts an integer into a string.
# The number becomes text.
# Example: 10 -> "10"

b = str(a)

print("\n2. Integer to String")
print("Converted Value:", b)
print("Converted Type:", type(b))


# 3. INTEGER TO BOOLEAN
# bool() converts an integer into a Boolean value.
#
# 0           -> False
# Any nonzero -> True

b = bool(a)

print("\n3. Integer to Boolean")
print("Converted Value:", b)
print("Converted Type:", type(b))

print("Boolean of 0:", bool(0))


# ============================================================
# SECTION 2: FLOAT CONVERSIONS
# ============================================================

print("\n========== FLOAT CONVERSIONS ==========")

a = 10.5

print("Original Value:", a)
print("Original Type:", type(a))


# 4. FLOAT TO INTEGER
# int() converts a float into an integer.
#
# IMPORTANT:
# It removes the decimal part.
# It does not round the number.
#
# int(10.9)  -> 10
# int(-10.9) -> -10

b = int(a)

print("\n4. Float to Integer")
print("Converted Value:", b)
print("Converted Type:", type(b))


# 5. FLOAT TO STRING
# str() converts a floating-point number into text.
#
# Example:
# 10.5 -> "10.5"

b = str(a)

print("\n5. Float to String")
print("Converted Value:", b)
print("Converted Type:", type(b))


# 6. FLOAT TO BOOLEAN
# bool() converts a float into a Boolean value.
#
# 0.0           -> False
# Nonzero float -> True

b = bool(a)

print("\n6. Float to Boolean")
print("Converted Value:", b)
print("Converted Type:", type(b))

print("Boolean of 0.0:", bool(0.0))


# ============================================================
# SECTION 3: STRING CONVERSIONS
# ============================================================

print("\n========== STRING CONVERSIONS ==========")


# 7. STRING TO INTEGER
# int() converts a valid integer string into an integer.
#
# Valid:   "100"
# Invalid: "hello"
# Invalid: "10.5"

a = "100"
b = int(a)

print("\n7. String to Integer")
print("Original Value:", repr(a)) # repr() shows the string representation
print("Original Type:", type(a))
print("Converted Value:", b)
print("Converted Type:", type(b))


# 8. STRING TO FLOAT
# float() converts a valid numeric string into a float.
#
# "10.5" -> 10.5
# "100"  -> 100.0

a = "10.5"
b = float(a)

print("\n8. String to Float")
print("Original Value:", repr(a))
print("Original Type:", type(a))
print("Converted Value:", b)
print("Converted Type:", type(b))


# 9. STRING TO BOOLEAN
# bool() checks whether a string is empty.
#
# Empty string     -> False
# Non-empty string -> True
#
# IMPORTANT:
# bool("False") returns True because the string is not empty.

a = "hello"
b = bool(a)

print("\n9. String to Boolean")
print("Original Value:", repr(a))
print("Original Type:", type(a))
print("Converted Value:", b)
print("Converted Type:", type(b))

print("Boolean of empty string:", bool(""))
print("Boolean of 'False':", bool("False"))


# ============================================================
# SECTION 4: BOOLEAN CONVERSIONS
# ============================================================

print("\n========== BOOLEAN CONVERSIONS ==========")

a = True

print("Original Value:", a)
print("Original Type:", type(a))


# 10. BOOLEAN TO INTEGER
# int() converts Boolean values into integers.
#
# True  -> 1
# False -> 0

b = int(a)

print("\n10. Boolean to Integer")
print("Converted Value:", b)
print("Converted Type:", type(b))

print("False to Integer:", int(False))


# 11. BOOLEAN TO FLOAT
# float() converts Boolean values into decimal numbers.
#
# True  -> 1.0
# False -> 0.0

b = float(a)

print("\n11. Boolean to Float")
print("Converted Value:", b)
print("Converted Type:", type(b))

print("False to Float:", float(False))


# 12. BOOLEAN TO STRING
# str() converts Boolean values into strings.
#
# True  -> "True"
# False -> "False"

b = str(a)

print("\n12. Boolean to String")
print("Converted Value:", repr(b))
print("Converted Type:", type(b))


# ============================================================
# SECTION 5: STRING TO COLLECTION CONVERSIONS
# ============================================================

print("\n========== STRING TO COLLECTIONS ==========")


# 13. STRING TO LIST
# list() converts a string into a list of characters.
#
# Each character becomes a separate element.
#
# "abc" -> ['a', 'b', 'c']

a = "abc"
b = list(a)

print("\n13. String to List")
print("Original Value:", repr(a))
print("Original Type:", type(a))
print("Converted Value:", b)
print("Converted Type:", type(b))


# 14. STRING TO TUPLE
# tuple() converts a string into a tuple of characters.
#
# A tuple is immutable.
# Its elements cannot be replaced after creation.
#
# "abc" -> ('a', 'b', 'c')

b = tuple(a)

print("\n14. String to Tuple")
print("Original Value:", repr(a))
print("Original Type:", type(a))
print("Converted Value:", b)
print("Converted Type:", type(b))


# 15. STRING TO SET
# set() converts a string into a set of unique characters.
#
# Duplicate characters are removed.
# Sets do not have a guaranteed display order.
#
# "aabbc" -> {'a', 'b', 'c'} (order may vary)

a = "aabbc"
b = set(a)

print("\n15. String to Set")
print("Original Value:", repr(a))
print("Original Type:", type(a))
print("Converted Value:", b)
print("Converted Type:", type(b))


# ============================================================
# SECTION 6: LIST CONVERSIONS
# ============================================================

print("\n========== LIST CONVERSIONS ==========")


# 16. LIST TO TUPLE
# tuple() converts a list into a tuple.
#
# List  -> Mutable
# Tuple -> Immutable
#
# [1, 2, 3] -> (1, 2, 3)

a = [1, 2, 3]
b = tuple(a)

print("\n16. List to Tuple")
print("Original Value:", a)
print("Original Type:", type(a))
print("Converted Value:", b)
print("Converted Type:", type(b))


# 17. LIST TO SET
# set() converts a list into a set.
#
# Duplicate elements are removed.
# The resulting set has no guaranteed order.
#
# [1, 2, 2, 3] -> {1, 2, 3}

a = [1, 2, 2, 3]
b = set(a)

print("\n17. List to Set")
print("Original Value:", a)
print("Original Type:", type(a))
print("Converted Value:", b)
print("Converted Type:", type(b))


# ============================================================
# SECTION 7: TUPLE CONVERSIONS
# ============================================================

print("\n========== TUPLE CONVERSIONS ==========")


# 18. TUPLE TO LIST
# list() converts a tuple into a list.
#
# Tuple -> Immutable
# List  -> Mutable
#
# (1, 2, 3) -> [1, 2, 3]

a = (1, 2, 3)
b = list(a)

print("\n18. Tuple to List")
print("Original Value:", a)
print("Original Type:", type(a))
print("Converted Value:", b)
print("Converted Type:", type(b))


# 19. TUPLE TO SET
# set() converts a tuple into a set.
#
# Duplicate elements are removed.
#
# (1, 2, 2, 3) -> {1, 2, 3}

a = (1, 2, 2, 3)
b = set(a)

print("\n19. Tuple to Set")
print("Original Value:", a)
print("Original Type:", type(a))
print("Converted Value:", b)
print("Converted Type:", type(b))


# ============================================================
# SECTION 8: SET CONVERSIONS
# ============================================================

print("\n========== SET CONVERSIONS ==========")

a = {1, 2, 3}

print("Original Value:", a)
print("Original Type:", type(a))


# 20. SET TO LIST
# list() converts a set into a list.
#
# IMPORTANT:
# Sets are unordered.
# Therefore, the resulting list order is not guaranteed.
#
# {1, 2, 3} -> [1, 2, 3] (order may vary)

b = list(a)

print("\n20. Set to List")
print("Converted Value:", b)
print("Converted Type:", type(b))


# 21. SET TO TUPLE
# tuple() converts a set into a tuple.
#
# The order of elements is not guaranteed.
#
# {1, 2, 3} -> (1, 2, 3) (order may vary)

b = tuple(a)

print("\n21. Set to Tuple")
print("Converted Value:", b)
print("Converted Type:", type(b))


# ============================================================
# SECTION 9: COMPLEX NUMBER CONVERSIONS
# ============================================================

print("\n========== COMPLEX CONVERSIONS ==========")


# 22. INTEGER TO COMPLEX
# complex() converts an integer into a complex number.
#
# A complex number has:
# Real part + Imaginary part
#
# 10 -> (10+0j)
#
# Real part      = 10
# Imaginary part = 0

a = 10
b = complex(a)

print("\n22. Integer to Complex")
print("Original Value:", a)
print("Original Type:", type(a))
print("Converted Value:", b)
print("Converted Type:", type(b))


# 23. FLOAT TO COMPLEX
# complex() converts a floating-point number into
# a complex number.
#
# 2.5 -> (2.5+0j)

a = 2.5
b = complex(a)

print("\n23. Float to Complex")
print("Original Value:", a)
print("Original Type:", type(a))
print("Converted Value:", b)
print("Converted Type:", type(b))


# 24. STRING TO COMPLEX
# complex() converts a correctly formatted numeric
# string into a complex number.
#
# The imaginary part uses the letter j.
#
# "2+3j" -> (2+3j)

a = "2+3j"
b = complex(a)

print("\n24. String to Complex")
print("Original Value:", repr(a))
print("Original Type:", type(a))
print("Converted Value:", b)
print("Converted Type:", type(b))



# ============================================================
# SECTION 10: CHECKING DATA TYPES
# ============================================================

print("\n========== CHECKING DATA TYPES ==========")

# type() identifies the data type of a value.

a = 10
b = 10.5
c = "Python"
d = True
e = [1, 2, 3]
f = (1, 2, 3)
g = {1, 2, 3}
h = 2 + 3j

print("Integer:", type(a))
print("Float:", type(b))
print("String:", type(c))
print("Boolean:", type(d))
print("List:", type(e))
print("Tuple:", type(f))
print("Set:", type(g))
print("Complex:", type(h))

