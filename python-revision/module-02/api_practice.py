import requests

url = "https://jsonplaceholder.typicode.com/users/1"
response = requests.get(url)
user = response.json()

# Exercise 1: Top-level dictionary values
print("--- Exercise 1 ---")
print(user["name"])
print(user["username"])
print(user["email"])
print(user["phone"])
print(user["website"])

# Exercise 2: Nested dictionary values
print("\n--- Exercise 2 ---")
print(user["address"]["city"])
print(user["address"]["street"])
print(user["company"]["name"])
print(user["address"]["geo"]["lat"])
print(user["address"]["geo"]["lng"])

# Exercise 3: Clean formatted profile
print("\n--- Exercise 3 ---")
print("USER PROFILE")
print("------------")
print(f"Name: {user['name']}")
print(f"Username: {user['username']}")
print(f"Email: {user['email']}")
print(f"City: {user['address']['city']}")
print(f"Company: {user['company']['name']}")



url = "https://jsonplaceholder.typicode.com/users/999"

try:
    response = requests.get(url)

    response.raise_for_status()

    user = response.json()
    print(user)

except requests.exceptions.HTTPError :
    print("HTTP Error:","Something went wrong while fetching user data.")


