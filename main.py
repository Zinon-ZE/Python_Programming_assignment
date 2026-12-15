import admin
import trainer
import member
import finance
import utils
print("Welcome to FitZone Gym!")
print("*"*20)
users_file = "data/users.csv"
roles = ["Admin", "Trainer", "Member", "Finance"]



def main():
    mode = (input('''choose mode:
        1 to SignUp
        2 to SignIn
        0 to exit
        : '''))
    match mode:
        case "1":
            sign_up()
        case "2":
            sign_in()
        case "0":
            print("Exiting the program.")
            exit()
        case _:
            print("Invalid choice.")


def sign_in():
    user = input("Enter your username: ")
    password = input("Enter your password: ")
    users_list = utils.file_read(users_file)
    print(users_list)
    for user_dict in users_list:
        if user_dict['username'] == user and user_dict['password'] == password and user_dict['status'] == 'Active':
            print("Sign in successful!")
            if user_dict['role'] == 'Admin':
                print("Welcome, Admin!")
                admin.admin_menu()
            elif user_dict['role'] == 'Trainer':
                print("Welcome, Trainer!")
                # Trainer functionalities can be added here
            elif user_dict['role'] == 'Member':
                print("Welcome, Member!")
                # Member functionalities can be added here
            elif user_dict['role'] == 'Finance':
                print("Welcome, Finance!")
                # Finance functionalities can be added here 
            return
        elif user_dict['username'] == user and user_dict['password'] == password and user_dict['status'] == 'Inactive':
            print("Your account is inactive.")
            return
    print("Invalid username or password.")
def sign_up():
    username = input("Enter username: ")
    password = input("Enter password: ")
    users_list = utils.file_read(users_file)
    utils.file_append(users_file, {
        "username": username,
        "password": password,
        "role": "Member",
        "status": "Active"
    })
    



main()