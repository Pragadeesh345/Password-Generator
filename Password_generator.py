import random

def generate_password():

    chars = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890"

    length = int(input("Enter password length: "))

    password = ""

    for i in range(length):
        c = random.choice(chars)
        password = password + c

    print("Password:", password)


while True:

    print("1 Generate password")
    print("2 Exit")

    choice = int(input("Enter choice: "))

    if choice == 1:
        generate_password()

    elif choice == 2:
        print("Exit")
        break

    else:
        print("Invalid choice")
