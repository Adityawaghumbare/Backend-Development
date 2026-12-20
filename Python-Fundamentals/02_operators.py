# 1. Arithmetic Operators
a = 10
b = 3

print("Addition:", a + b)
print("Subtraction:", a - b)
print("Multiplication:", a * b)
print("Division:", a / b)
print("Floor Division:", a // b)
print("Modulus:", a % b)
print("Exponentiation:", a ** b)


# 2. Comparison Operators
x = 10
y = 5

print("Equal:", x == y)
print("Not Equal:", x != y)
print("Greater Than:", x > y)
print("Less Than:", x < y)
print("Greater Than or Equal:", x >= y)
print("Less Than or Equal:", x <= y)


# 3. Assignment Operators
num = 10

num += 5
print("After +=:", num)

num -= 3
print("After -=:", num)

num *= 2
print("After *=:", num)

num /= 4
print("After /=:", num)


# 4. Logical Operators
age = 22
has_id = True

print("AND:", age >= 18 and has_id)
print("OR:", age >= 18 or has_id)
print("NOT:", not has_id)


# 5. Membership Operators
fruits = ["apple", "banana", "mango"]

print("apple in fruits:", "apple" in fruits)
print("grapes not in fruits:", "grapes" not in fruits)


# 6. Identity Operators
list1 = [1, 2, 3]
list2 = list1
list3 = [1, 2, 3]

print("list1 is list2:", list1 is list2)
print("list1 is list3:", list1 is list3)
print("list1 == list3:", list1 == list3)


# 7. Bitwise Operators
p = 5
q = 3

print("Bitwise AND:", p & q)
print("Bitwise OR:", p | q)
print("Bitwise XOR:", p ^ q)
print("Bitwise NOT:", ~p)
print("Left Shift:", p << 1)
print("Right Shift:", p >> 1)