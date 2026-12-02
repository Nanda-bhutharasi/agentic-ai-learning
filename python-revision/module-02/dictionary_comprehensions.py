# Exercise 1 – Square dictionary

numbers = [1, 2, 3, 4, 5]

# Create a dictionary where each number is the key and its square is the value.

square_dictionary = {number : number ** 2 for number in numbers}

print(square_dictionary)

# Exercise 2 – Filter users

users = {
    "Alex": 25,
    "John": 17,
    "Rahul": 23,
    "Sam": 16,
    "David": 30
}

# Create a dictionary containing only users whose age is greater than or equal to 18.

adult_dictionary = {
    
    name:age 
    for name , age in users.items()
    if age >= 18
}

print(adult_dictionary)

# Exercise 3 – AI-related

scores = {
    "Python": 90,
    "Java": 45,
    "JavaScript": 85,
    "React": 35,
    "Machine Learning": 95
}

# Create a dictionary containing only subjects with scores greater than or equal to 80.

high_scores ={
    subject:score
    for  subject , score in scores.items()
    if score >= 80
}

print(high_scores)