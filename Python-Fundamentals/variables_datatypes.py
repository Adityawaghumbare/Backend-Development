# ==========================================
# 01. VARIABLES AND DATA TYPES
# ==========================================

# 1. VARIABLES

# Creating variables
name = "Aditya"
age = 20
height = 5.9
is_student = True

print("\nName:", name)
print("Age:", age)
print("Height:", height)
print("Is Student:", is_student)


# 2. MULTIPLE VARIABLE ASSIGNMENT
a, b, c = 10, 20, 30

print("\nA:", a)
print("B:", b)
print("C:", c)

# Assigning the same value to multiple variables
x = y = z = 100

print("\nX:", x)
print("Y:", y)
print("Z:", z)

# 3. BASIC DATA TYPES

# Integer (int)
number = 25
print("\nInteger:", number)
print(type(number))

# Float (float)
price = 99.50
print("\nFloat:", price)
print(type(price))

# String (str)
city = "Pune"
print("\nString:", city)
print(type(city))

# Boolean (bool)
is_active = True
print("\nBoolean:", is_active)
print(type(is_active))

# 4. COLLECTION DATA TYPES

# List
fruits = ["Apple", "Banana", "Mango"]
print("\nList:", fruits)
print(type(fruits))

# Tuple
coordinates = (10, 20, 30)
print("\nTuple:", coordinates)
print(type(coordinates))

# Set
unique_numbers = {10, 20, 30}
print("\nSet:", unique_numbers)
print(type(unique_numbers))

# Dictionary
student = {
    "name": "Aditya",
    "age": 20,
    "course": "Computer Engineering"
}

print("\nDictionary:", student)
print(type(student))

# 5. NONE DATA TYPE

result = None
print("\nResult:", result)
print(type(result))


# 6. CHECKING DATA TYPES

value1 = 100
value2 = 10.5
value3 = "Python"
value4 = True

print(type(value1))
print(type(value2))
print(type(value3))
print(type(value4))


# 7. TYPE CONVERSION (TYPE CASTING)

# Integer to Float
a = 10
b = float(a)

print("\nInteger to Float:", b)
print(type(b))

# Float to Integer
x = 15.75
y = int(x)

print("\nFloat to Integer:", y)
print(type(y))

# Integer to String
number = 100
text = str(number)

print("\nInteger to String:", text)
print(type(text))

# String to Integer
age = "20"
converted_age = int(age)

print("\nString to Integer:", converted_age)
print(type(converted_age))

# String to Float
price = "99.50"
converted_price = float(price)

print("\nString to Float:", converted_price)
print(type(converted_price))

# 8. VARIABLE NAMING RULES

# Valid variable names
first_name = "Aditya"
student_age = 20
_marks = 85
totalMarks = 450

# Invalid variable names 
# 1name = "Aditya"
# first-name = "Aditya"
# class = "Computer"

# 9. VARIABLE VALUE REASSIGNMENT

score = 50
print("\nOriginal Score:", score)

score = 100
print("Updated Score:", score)