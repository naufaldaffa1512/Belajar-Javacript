def login():
    username = input("Enter your username: ")
    password = input("Enter your password: ")

    with open("Akun Nasabah.txt", "r") as file:
        for line in file:
            stored_username, stored_password = line.strip().split(": ")
            if username == stored_username and password == stored_password:
                print("Login successful!")
                return True

    print("Invalid username or password.")
    return False

login()