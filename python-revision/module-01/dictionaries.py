# Exercise 1 – Basic operations
student = {
    "name": "Rahul",
    "age": 22,
    "course": "MCA",
    "city": "Hyderabad"
}

# Print the student's name.
print(student["name"])
# Print the student's age.
print(student["age"])
# Add a new key "college" with any college name.
student["college"] = "CBIT"
# Update the age to 23.
student["age"]=23
# Remove the "city" key.
student.pop("city")
# Print all keys.
print(student.keys())
# Print all values.
print(student.values())
# Print the total number of key-value pairs.
print(len(student))
    


# Exercise 2 – Iteration
marks = {
    "Maths": 85,
    "Python": 92,
    "Java": 88,
    "English": 78
}

for key, value in marks.items():
    print(f"{key} : {value}")



# Exercise 3 – Nested dictionaries
employees = {
    "emp1": {
        "name": "Alex",
        "department": "Engineering",
        "salary": 50000
    },

    "emp2": {
        "name": "John",
        "department": "Testing",
        "salary": 45000
    }
}

# Print Alex's department.
print(employees["emp1"]["department"])

# Print John's salary.
print(employees["emp2"]["salary"])

# Change Alex's salary to 55000.
employees["emp1"]["salary"]=55000

# Add a new employee emp3 with your own details.
employees.update({
    "emp3": {
            "name": "Ben",
            "department": "devops",
            "salary": 52000
        }   
})