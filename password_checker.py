def check_password(password):
    score = 0

    #Rule 1: Length check
    if len(password) >= 8:
        score += 1

    #Rule 2: Check for uppercase
    has_upper = False
    for char in password:
        if char.isupper():
            has_upper = True
    if has_upper:
        score += 1

    #Rule 3: Check for lowercase
    has_lower = False
    for char in password:
        if char.islower():
            has_lower = True
    if has_lower:
        score += 1

    #Rule 4: Check for numbers
    has_number = False
    for char in password:
        if char.isdigit():
            has_number = True
    if has_number:
        score += 1

    #Rule 5: Check for special characters
    special_characters = "!@#$%^&*"
    has_special = False
    for char in password:
        if char in special_characters:
            has_special = True
    if has_special:
        score += 1

    #Rating system
    if score <= 2:
        return "Weak"
    elif score == 3 or score == 4:
        return "Moderate"
    else:
        return "Strong"


#Get input from user
password = input("Enter your password: ")
strength = check_password(password)

print("Password strength:", strength)

    
