def validate_username(username):
    if not any(char.isdigit() for char in username):
        print("\nUsername must contain a number")
        return False

    elif not 5 <= len(username) <= 15:
        print("\nUsername must be between 5 and 15 characters")
        return False

    elif " " in username:
        print("\nUsername must not contain any spaces")
        return False

    elif not username[0].isalpha():
        print("Username must start with a letter")
        return False

    else:
        return True

def enter_username():
    username = input("Enter your username: ")
    username = username.strip().lower()
    return username

while True:
    username1 = enter_username()
    valid = validate_username(username1)
    if valid:
        print("Username accepted")
        print(f"Your username is: {username1}")
        break
    elif not valid:
        continue
    
    