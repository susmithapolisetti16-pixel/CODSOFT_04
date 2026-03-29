# Contact Book Application

contacts = {}

while True:
    print("\n📒 Contact Book")
    print("1. Add Contact")
    print("2. View Contacts")
    print("3. Search Contact")
    print("4. Update Contact")
    print("5. Delete Contact")
    print("6. Exit")

    choice = input("Enter your choice: ")

    # Add Contact
    if choice == "1":
        name = input("Enter name: ")
        phone = input("Enter phone: ")
        email = input("Enter email: ")
        contacts[name] = {"phone": phone, "email": email}
        print("Contact added successfully!")

    # View Contacts
    elif choice == "2":
        if contacts:
            for name, details in contacts.items():
                print(f"{name} - {details['phone']} - {details['email']}")
        else:
            print("No contacts found.")

    # Search Contact
    elif choice == "3":
        name = input("Enter name to search: ")
        if name in contacts:
            print(contacts[name])
        else:
            print("Contact not found.")

    # Update Contact
    elif choice == "4":
        name = input("Enter name to update: ")
        if name in contacts:
            phone = input("Enter new phone: ")
            email = input("Enter new email: ")
            contacts[name] = {"phone": phone, "email": email}
            print("Contact updated!")
        else:
            print("Contact not found.")

    # Delete Contact
    elif choice == "5":
        name = input("Enter name to delete: ")
        if name in contacts:
            del contacts[name]
            print("Contact deleted!")
        else:
            print("Contact not found.")

    # Exit
    elif choice == "6":
        print("Exiting... 👋")
        break

    else:
        print("Invalid choice, try again!")