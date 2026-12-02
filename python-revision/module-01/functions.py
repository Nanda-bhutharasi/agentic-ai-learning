# Exercise 1 – Basic function

def greet():
    print("Welcome to Agentic AI Learning!")
    

# Exercise 2 – Parameters
# Create a function called calculate_square(number).
# It should return the square of a number.

def calculate_square(number):
    return number*number


# Exercise 3 – Multiple parameters
# Create a function called calculate_total(price, quantity).

# It should:
# 1. Multiply price by quantity.
# 2. Return the total.

def calculate_total(price, quantity):
    return quantity*price


# Exercise 4 – Default parameters
def create_profile(name, role="AI Engineer"):
    print(f"{name} : {role}")
    

greet()
print(calculate_square(9))
print(calculate_total(20,10))
create_profile("caroline")
create_profile("Rahul", "Python Developer")