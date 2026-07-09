import random
import string
def generate_password(length):
    characters = string.ascii_letters + string.digits + string.punctuation

    password = ""

    for i in range(length):
        password += random.choice(characters)

    return password

try:
    length = int(input("Enter password length: "))

    if length < 6:
        print("Password length must be at least 6")
    else:
        password = generate_password(length)

        print("Generated password:")
        print(password)

except ValueError:
    print("Please enter a valid number!")
