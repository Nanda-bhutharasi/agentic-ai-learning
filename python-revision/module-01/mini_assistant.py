user = {
    "name": "Alex",
    "messages": []
}

def add_message(user, message):
    user["messages"].append(message)
    

def get_message_count(user):
    return len(user["messages"])


def get_latest_message(user):
    if not user["messages"]:
        return None

    return user["messages"][-1]

def display_user(user):
    print(f"User: {user["name"]}")
    
    print("Conversation:")
    for message in user["messages"]:
        print(message)
        
    print(f"Total messages: {get_message_count(user)}")
    

add_message(user, "What is LangGraph?")

display_user(user)