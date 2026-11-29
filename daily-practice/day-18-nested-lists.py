# Day 18: Python Nested Lists

# 1. Creating a nested list
fruits = [
    ["apple", "banana", "mango"],
    ["orange", "grapes", "kiwi"]
]

print(fruits)


# 2. Accessing elements
print(fruits[0])
print(fruits[0][1])
print(fruits[1][2])


# 3. Changing an element
fruits[0][1] = "pineapple"
print(fruits)


# 4. Looping through a nested list
for row in fruits:
    for fruit in row:
        print(fruit)


# 5. Creating a student marks table
students = [
    ["Haris", 85, 90],
    ["Ali", 75, 80],
    ["Ahmed", 95, 88]
]

for student in students:
    print(f"Name: {student[0]}, Marks: {student[1:]}")
