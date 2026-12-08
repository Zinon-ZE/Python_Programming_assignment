import config


def file_read(user_file):
    users_list = []

    with open(user_file, 'r') as file:
        header = file.readline().strip().split(',')

        for line in file:
            row = line.strip().split(',')

            row_dict = {header[i]: row[i] for i in range(len(header))}

            users_list.append(row_dict)

    return users_list
def file_write(user_file, users_list):
    with open(user_file, 'w') as file:
        if users_list:
            header = list(users_list[0].keys())
            file.write(','.join(header) + '\n')
            for user in users_list:
                row = [str(user[key]) for key in header]
                file.write(','.join(row) + '\n')


def file_append(user_file, user_dict):
    with open(user_file, 'a') as file:
        row = [user_dict[key] for key in user_dict.keys()]
        file.write(','.join(row) + '\n') 
        
def remove_staff(user_file, username):
    users_list = file_read(user_file)
    if username not in [user['username'] for user in users_list]:
        print(f"User '{username}' not found.")
        return False
    else:
        for i, user in enumerate(users_list):
            if user['username'] == username:
                users_list.pop(i)
                file_write(user_file, users_list)
                break
        print(f"User '{username}' has been deleted.")
        return True


users_list = file_read(config.users_file)
print(users_list)