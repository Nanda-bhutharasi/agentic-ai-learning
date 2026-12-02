# Exercise 1 – Using *args
# Create a function called calculate_sum().

# Requirements:
# - Accept any number of numbers.
# - Calculate their sum.
# - Return the result.

def calculate_sum(*args):
    sum = 0
    for arg in args:
        sum +=arg
    return sum

print(calculate_sum(10, 20))
print(calculate_sum(10, 20, 30, 40))



# Exercise 2 – Using **kwargs
# Create a function called display_profile().

# Requirements:
# - Accept any number of keyword arguments.
# - Print every key and value.

def display_profile(**kargs):
    
    for key , value in kargs.items():
        print(f"{key} : {value}")
    

display_profile(
    name="Alex",
    age=25,
    city="Hyderabad",
    profession="AI Engineer"
)



# Exercise 3 – Both together

def create_order(customer, *items, **details):
    print(f"customer: {customer}")
    print(f"Items:{items}")
    print("Additional details:")
    for key , value in details.items():
            print(f"{key} : {value}")
    
    

create_order(
    "Alex",
    "Laptop",
    "Mouse",
    "Keyboard",
    payment="UPI",
    delivery="Express"
)

