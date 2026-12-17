
# Day 19: Python Exception Handling


try:
    number = int(input("Enter a number: "))
    print("Your number is:", number)

except ValueError:
    print("Please enter a valid number.")



try:
    num1 = int(input("Enter first number: "))
    num2 = int(input("Enter second number: "))

    result = num1 / num2
    print("Result:", result)

except ZeroDivisionError:
    print("You cannot divide by zero.")

except ValueError:
    print("Please enter valid numbers.")



try:
    fruits = ["Apple", "Banana", "Mango"]

    index = int(input("Enter an index (0-2): "))
    print(fruits[index])

except IndexError:
    print("Invalid list index.")

except ValueError:
    print("Please enter a valid number.")



try:
    age = int(input("Enter your age: "))

except ValueError:
    print("Invalid age.")

else:
    print("Your age is:", age)



try:
    number = int(input("Enter a number: "))
    print("Number:", number)

except ValueError:
    print("Invalid input.")

finally:
    print("Program has finished.")


