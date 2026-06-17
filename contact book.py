contacts={}
while True:
    print("\n===== CONTACT BOOK =====")
    print("1. Add Contact")
    print("2. View Contacts")
    print("3. Search Contact")
    print("4. Delete Contact")
    print("5. Exit")
    choice = input("Enter Choice: ")
    if choice == '1':
        name = input("Enter Name: ")
        phone = input("Enter Phone Number: ")
        contacts[name] = phone
        print("Contact Added Successfully!")
    elif choice == '2':
        if contacts:
            print("\n--- CONTACTS ---")
            for name, phone in contacts.items():
                print(f"Name: {name}, Phone: {phone}")
        else:
            print("No contacts found.")
    elif choice == '3':
        search_name = input("Enter Name to Search: ")
        if search_name in contacts:
            print(f"Name: {search_name}, Phone: {contacts[search_name]}")
        else:
            print("Contact not found.")
    elif choice == '4':
        delete_name = input("Enter Name to Delete: ")
        if delete_name in contacts:
            del contacts[delete_name]
            print("Contact Deleted Successfully!")
        else:
            print("Contact not found.")
    elif choice == '5':
        print("Exiting Contact Book. Goodbye!")
        break
    else:
        print("Invalid Choice. Please Try Again.")
