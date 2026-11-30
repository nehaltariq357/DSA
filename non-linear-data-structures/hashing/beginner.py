
#beginner 
users = [
    "ali@gmail.com",
    "ahmed@gmail.com",
    "hamza@gmail.com",
    "sara@gmail.com"
    # 49.99M
    
]

def login(email):
    for user in users:
        if user == email:
            return "Login Success"
    return "User not found"


print(login("alia@gmail.com"))