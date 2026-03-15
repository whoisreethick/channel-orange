# type: ignore
# Create a second room called "Secret" with 2 different users in it
# Write a function called user_join(room, username) that adds the user to the list and prints "Reethick joined Secret"
# Call show_room_status on both rooms at the end

def show_room(user_in_rooms):
    for user in user_in_rooms:
        if user[{"status"}] == "Online":
            print(f"{user[{"name"}]} is online")
        else:
            # 
            print(f"user[{"name"}] is currently offline.")

def rules():
    print("""This is a Secret Room. Please follow the rules of the room. 
            1. Do not share the key to any person without prior permission of the Owner.
           As we do not and cannot see your messages, we cannot help you if any mishap occurs in case of a key leak.
          Please remember and follow as appropriate.""")

def room(user_name_status, user_name):
    if user_name_status:
        print(f"{user_name} has entered the chat room. Welcome!")
    else:
        print(f"{user_name} is not active.")

def secret_room(user_name, key):
    if key:
        print(f"{user_name} joined the Room. Welcome!")
        rules()
    else:
        print(f"{user_name} cannot join room, as you do not meet requirements.")

def log(user_in_rooms):
    for user in user_in_rooms:
        if not user["status"]:
            user["status"] = "Online"
        else: 
            pass


users= [{}]


# room(name_status, name)
# secret_room(name, auth_key)