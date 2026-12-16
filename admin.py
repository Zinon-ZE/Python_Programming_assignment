import utils 
import config
def admin_menu():
    choice = input("Admin Menu:\n1. Staff Account Management\n2. Member Account Management\n3. Settings\nEnter your choice: ")
    match choice:
        case "1":
            staff_account_management()
        case "2":
            member_account_management()
        case "3":
            settings()  

def staff_account_management():
    choice = input("Staff Account Management:\n1. Add Staff\n2. Remove Staff\n3. Update Staff\n4. View Staff\nEnter your choice: ")
    match choice:
        case "1":
            add_staff()
            
        case "2":
            remove_staff()
        case "3":
            update_staff()
        case "4":
            view_staff()

def add_staff():

    username = input("Enter username: ")
    password = input("Enter password: ")
    role = input("Finance or Trainer")
    role = role.lower()
    if role == "trainer":
        adding_trainer = utils.file_append(config.users_file,{
                "username": username,
                "password": password,
                "role": "Trainer",
                "status": "Active"
                })
    elif role =="finance":
        adding_trainer = utils.file_append(config.users_file,{
                "username": username,
                "password": password,
                "role": "Finance",
                "status": "Active"
                })
    else:
        print("Can only add trainer and finance")

def remove_staff():
    deleting_trainer = utils.remove_staff(config.users_file, input("Enter username to delete: "))
    


def update_staff():
    username=input("Enter username to update: ")
    users_list = utils.file_read(config.users_file)
    for user in users_list:
        if user['username'] == username:
            print("Press enter to keep the current value.")
            new_password = input(f"Enter new password (current: {user['password']}): ")
            new_role = input(f"Enter new role (current: {user['role']}): ")
            new_status = input(f"Enter new status (current: {user['status']}): ")
            if new_password:
                user['password'] = new_password
            if new_role:
                user['role'] = new_role
            if new_status:
                user['status'] = new_status
            utils.file_write(config.users_file, users_list)
            print("User updated successfully.")
            return  
            
def view_staff():
    users_list = utils.file_read(config.users_file)
    print("Staff List:")
    for user in users_list:
        if user['role'] in ['Trainer', 'Finance']:
            print(f"Username: {user['username']}, Role: {user['role']}, Status: {user['status']}")



def member_account_management():
    choice = input("Member Account Management:\n1. View Member\n2. Update Member\nEnter your choice: ")
    match choice:
        case "1":
            view_member()
        case "2":
            deactivate_member()

def view_member():
    users_list = utils.file_read(config.users_file)
    print("Member List:")
    for user in users_list:
        if user['role'] == 'Member':
            print(f"Username: {user['username']}, Status: {user['status']}")
def deactivate_member():
    users_list = utils.file_read(config.users_file)
    username = input("Enter the username of the member to deactivate: ")
    for user in users_list:
        if user['username'] == username and user['role'] == 'Member':
            user['status'] = "Inactive"
            utils.file_write(config.users_file, users_list)
            print("Member deactivated successfully.")
            return

def settings():
    choice = input("Settings:\n1. View Settings\n2. Update Settings\nEnter your choice: ")
    match choice:
        case "1":
            view_settings()
        case "2":
            update_settings()

def view_settings():
    with open(config.settings_file, 'r') as file:
        settings=file.read()
        print("Current Settings:")
        print(settings)

def update_settings():
    with open(config.settings_file, 'r+') as file:
              settings=file.read()
              print("Current Settings:")
              print(settings)
    with open(config.settings_file, 'w') as file:
              new_setting=int(input("Max Booking: "))
              file.write(f"max_booking={new_setting}")


