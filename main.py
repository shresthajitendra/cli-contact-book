def add_contact(contacts):
    name = input("Enter contact name: ").strip()
    if not name:
        print("Name cannot be empty.")
        return
    phone = input("Enter contact phone number: ").strip()
    email = input("Enter contact email: ").strip()
    contact = {
        "name": name,
        "phone": phone,
        "email": email
    }
    contacts.append(contact)
    print(f"Contact {name} added successfully.")

def print_contact(contact, index=None):
    prefix = f"{index}. " if index is not None else ""
    print(f"{prefix}Name: {contact['name']}")
    print(f"   Phone: {contact['phone']}")
    print(f"   Email: {contact['email']}")
    print()

def view_contacts(contacts):
    if not contacts:
        print("No contacts available.")
        return
    print("Contacts List:")
    for index,contact in enumerate(contacts, start=1):
        print_contact(contact, index)

def search_contact(contacts):
    query = input("Enter search name or phone: ").strip().lower()
    if not query:
        print("Search query cannot be empty.")
        return
    matches = []
    for contact in contacts:
        if query in contact['name'].lower() or query in contact['phone'].lower():
            matches.append(contact)
    if not matches:
        print("No matching contacts found.")
        return
    print("Matching Contacts:")
    for index , contact in enumerate(matches, start=1):
        print_contact(contact, index)

def delete_contact(contacts):
    if not contacts:
        print("No contacts available to delete.")
        return
    query = input("Enter name or phone of contact to delete(exact matching name or phone is expected): ").strip().lower()
    if not query:
        print("Delete query cannot be empty.")
        return
    for index, contact in enumerate(contacts):
        if query == contact['name'].lower() or query == contact['phone'].lower():
            name = contact['name']
            del contacts[index]
            print(f"Contact {name} deleted successfully.")
            return
    print("No matching contact found to delete.")

def main():
    contacts = []
    while True:
        print("\nContact Management System")
        print("1. Add Contact")
        print("2. View Contacts")
        print("3. Search Contact")
        print("4. Delete Contact")
        print("5. Exit")
        choice = input("Enter your choice (1-5): ").strip()
       
        if not choice.isdigit() or int(choice) not in range(1, 6):
            print("Invalid input. Please enter a number between 1 and 5.")
            continue
        
        if choice == '1':
            add_contact(contacts)
        elif choice == '2':
            view_contacts(contacts)
        elif choice == '3':
            search_contact(contacts)
        elif choice == '4':
            delete_contact(contacts)
        elif choice == '5':
            print("Exiting the program.")
            break

if __name__ == "__main__":
    main()