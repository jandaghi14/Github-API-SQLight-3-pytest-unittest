from client import get_user , get_repos
from cache import clear_cache

print("=============================")
print("====Github User Analyzer=====")
print("=============================")
print("1. Search user")
print("2. View user top repos")
print("3. Clear cache")
print("4. Exit")
print("=============================")

while True:
    choice = input("Enter your choice:")

    if choice == "1":
        user_name = input("Please enter the username:")
        user = get_user(user_name)
        print(user)
        
    
        if user is None:
            print("User not found!")
        else:
            print(f"\nUsername: {user['login']}")
            print(f"Name: {user['name']}")
            print(f"Public Repos: {user['public_repos']}")
            print(f"Followers: {user['followers']}")
            print(f"Following: {user['following']}\n")
        
    elif choice == "2":
        user_name = input("Please enter the username to get its top 5 reposes:")
        print(get_repos(user_name))
        
    elif choice == "3":
        clear_cache()
        print("The cache is cleared now.")
        3
    elif choice == "4":
        print("GOODBYE!")
        break
    else: 
        continue

        




