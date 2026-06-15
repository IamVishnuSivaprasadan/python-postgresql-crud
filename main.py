from crud import(
    get_users,
    create_user,
    get_user_by_name,
    update_user_email,
    delete_user
)

def print_user(user):
    print(
        f"""
        ID: {user[0]}
        Name: {user[1]}
        Email: {user[2]}
        Created: {user[3]}
        """
    )


print("welcome")
print("enter 1 to create user")
print("enter 2 to read users")
print("enter 3 to search user")
print("enter 4 to update email")
print("enter 5 to delete user")




try:
    getinput = int(
        input("enter choice : ")
        )
except ValueError:
    print("Invalid Choice")
    exit()


if getinput == 1 :
    name = input("enter name : ").strip()
    email = input("enter email : ").strip()

    if not name:
        print("Name cannot be empty")
    
    elif not email:
        print("Email cannot be empty")
        
    else:
        create_user( name , email )

elif getinput == 2 :
    users = get_users()
    for user in users:
        print_user(user)

elif( getinput == 3):
    name = input("enter name : ").strip()
    users = get_user_by_name(name)
    for user in users:
        print_user(user)

elif( getinput == 4 ):
    user_id = int(input("Enter USERID : "))
    new_email = input("Enter New Email : ").strip()
    if not new_email:
        print("Email cannot be empty")
    else:
        update_user_email(user_id, new_email)

elif(getinput == 5):
    try:
       user_id = int(input("enter userID"))
       delete_user(user_id)

    except ValueError:
       print("Enter valid id")
        
else:
    print("Invalid Input")