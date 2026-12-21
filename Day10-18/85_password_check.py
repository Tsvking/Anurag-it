minimum_length = 8
password = input("Enter a password: ")

requirements = []
if len(password) < minimum_length:
    requirements.append(f"at least {minimum_length} characters")
if not any(character.isupper() for character in password):
    requirements.append("an uppercase letter")
if not any(character.islower() for character in password):
    requirements.append("a lowercase letter")
if not any(character.isdigit() for character in password):
    requirements.append("a digit")
if not any(not character.isalnum() and not character.isspace() for character in password):
    requirements.append("a special character")

if requirements:
    print("Invalid password. It must contain " + ", ".join(requirements) + ".")
else:
    print("Password is valid.")