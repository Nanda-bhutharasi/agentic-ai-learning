# Exercise 1
# Create a program that:
# - Accepts two numbers.
# - Divides the first number by the second.
# - Handles ZeroDivisionError.
# - Handles ValueError.

def divide():
    try:
        num1 = int(input("Enter a number: "))
        num2 = int(input("Enter a number: "))

        result = num1 / num2
        return result

    except ValueError:
        print("Please enter valid numbers.")

    except ZeroDivisionError:
        print("Cannot divide by zero!")

print(divide())
   

# Exercise 2
# Create a function called get_age(age).

# Requirements:
# - Convert the input into an integer.
# - If conversion succeeds, return the age.
# - If conversion fails, print "Invalid age" and return None.
# - Always print "Age verification completed" using finally.

def get_age(age):
    
    try:
        age = int(age)
        return age
    except ValueError:
        print("Invalid age")
        return None
    finally:
        print("Age verification completed")
        
get_age(18)
# get_age("eight")


# Exercise 3 – AI-related
# Create a function called process_user(user).

# Requirements:
# 1. Return the user's name.
# 2. If the "name" key doesn't exist, handle KeyError.
# 3. If the user dictionary is None, handle the error gracefully.
# 4. Return "Unknown User" when something goes wrong.

def process_user(user):
    try:
        return user["name"]

    except (KeyError, TypeError):
        return "Unknown User"
                
    
user = {
    "name": "Alex",
    "age": 25
}    

process_user(user)