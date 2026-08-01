contacts = {}

print("Welcome to your Contact Book!")

while True:
    print("\n1. Add contact")
    print("2. View all contacts")
    print("3. Search contact")
    print("4. Delet contact")
    print("5.Exit")
    
    choice = input("Choose an option (1-5): ")
    
    if choice == "1":
        name = input("Enter name: ")
        phone = input("Enter phone number: ")
        contacts[name] = phone
        print(name, "added!")
    elif choice == "2":
        for name, phone in contacts.items():
            print(name, "-", phone)

    elif choice == "3":
        search_name = input("Enter name to search: ")
        if search_name in contacts:
            print(search_name, "-", contacts[search_name])
        else:
            print("Contact not found.")
    elif choice == "4":
        del_name = input("Enter name to delete: ").strip().lower()
        found = False
        for name in list(contacts):
            if name.strip().lower() == del_name:
                del contacts[name]
                print(name, "deleted!")
                found = True
        if not found:
            print("Contact not found.")
    elif choice == "5":
        print("Goodbye!")
        break
    
    else:
        print("That option isn't ready yet — coming next!")


