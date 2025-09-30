"""Q4: Create a program that will allow the user to easily manage a list of names. You should display a menu that will allow them to add a name to the list, change a name in thelist, delete a name from the list or view all the names in the list. There should also be a menu option to allow the user to end the program. If they select an option that is not relevant, then it should display a suitable message. After they have made a selection to either add a name, change a name, delete a name or view all the names, they should see the menu again without having to restart the program. The program should be made as easy to use as possible."""


names = []
def display_menu():
    print("\nMenu:")
    print("1. Add a name")
    print("2. Change a name")
    print("3. Delete a name")
    print("4. View all names")
    print("5. Exit")

def add_name():
    name = input("Enter the name to add: ")
    names.append(name)
    print(f"{name} has been added.")

def change_name():
    old_name = input("Enter the name to change: ")
    if old_name in names:
        new_name = input("Enter the new name: ")
        index = names.index(old_name)
        names[index] = new_name
        print(f"{old_name} has been changed to {new_name}.")
    else:
        print(f"{old_name} not found in the list.")

def delete_name():
    name  = input("Enter the name to delete: ")
    if name in names:
        names.remove(name)
        print(f"{name} has been deleted.")
    else:
        print(f"{name} not found in the list.")

def view_names():
    if names:
        print("Names in the list: ")
        for name in names:
            print(name)
    else:
        print("The list is empty.")

while True:
    display_menu()
    choice = input("Select an option (1 - 5): ")
    if choice == '1':
        add_name()
    elif choice == '2':
        change_name()
    elif choice == '3':
        delete_name()
    elif choice == '4':
        view_names()
    elif choice == '5':
        print("Exiting the program.")
        break
    else:
        print("Invalid option. Please try again.")
    