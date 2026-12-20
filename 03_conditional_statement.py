# 1. Simple if Statement
age = 20

if age >= 18:
    print("You are eligible to vote")


# 2. if-else Statement
number = 7

if number % 2 == 0:
    print("Even Number")
else:
    print("Odd Number")


# 3. if-elif-else Statement
marks = 75

if marks >= 90:
    print("Grade: A")
elif marks >= 75:
    print("Grade: B")
elif marks >= 60:
    print("Grade: C")
elif marks >= 40:
    print("Grade: D")
else:
    print("Fail")


# 4. Nested if Statement
age = 22
has_id = True

if age >= 18:
    if has_id:
        print("Entry Allowed")
    else:
        print("ID Required")
else:
    print("You are underage")


# 5. Multiple Conditions using Logical Operators
username = "admin"
password = "12345"

if username == "admin" and password == "12345":
    print("Login Successful")
else:
    print("Invalid Username or Password")


# 6. Check Positive, Negative or Zero
number = -5

if number > 0:
    print("Positive Number")
elif number < 0:
    print("Negative Number")
else:
    print("Zero")


# 7. Check Leap Year
year = 2024

if (year % 400 == 0) or (year % 4 == 0 and year % 100 != 0):
    print("Leap Year")
else:
    print("Not a Leap Year")


# 8. Ternary Conditional Expression
age = 17

result = "Adult" if age >= 18 else "Minor"

print(result)


# 9. Conditional Statement with Membership Operator
fruits = ["apple", "banana", "mango"]
fruit = "apple"

if fruit in fruits:
    print("Fruit is available")
else:
    print("Fruit is not available")


# 10. Pass Statement
number = 10

if number > 0:
    pass  # Placeholder for future code
else:
    print("Number is not positive")