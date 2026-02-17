import sys

# Simulated user database: username -> password
user_db = {
    "admin": "secret123",
    "user1": "pass1"
}

# Pre-defined access code
VALID_ACCESS_CODE = "ACCESS2025"

def login():
    print("\n--- Login System ---")
    username = input("Username: ")
    password = input("Password: ")
    
    if username in user_db and user_db[username] == password:
        print(f"Welcome, {username}!")
        access_code = input("Enter Access Code: ")
        
        if access_code == VALID_ACCESS_CODE:
            print("Access Granted!")
            return True, username
        else:
            print("Invalid Access Code.")
            return False, None
    else:
        print("Invalid Username or Password.")
        return False, None

def main():
    logged_in = False
    current_user = None
    
    while True:
        if not logged_in:
            print("\n1. Login")
            print("2. Exit")
            choice = input("Choose an option: ")
            
            if choice == "1":
                logged_in, current_user = login()
            elif choice == "2":
                print("Exiting Program.")
                sys.exit()
            else:
                print("Invalid Choice.")
        else:
            print(f"\n--- Logged in as: {current_user} ---")
            print("1. View Protected Data")
            print("2. Logout")
            choice = input("Choose an option: ")
            
            if choice == "1":
                print("!!! Secret Data !!!")
            elif choice == "2":
                print("Logging out...")
                logged_in = False
                current_user = None
            else:
                print("Invalid Choice.")

if __name__ == "__main__":
    main()

