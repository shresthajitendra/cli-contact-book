contacts = []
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

def view_contacts(contacts):
    if not contacts:
        print("No contacts available.")
        return
    print("Contacts List:")
    for index,contact in enumerate(contacts, start=1):
        print(f"{index}. Name: {contact['name']}")
        print(f"   Phone: {contact['phone']}")
        print(f"   Email: {contact['email']}")
        print()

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
        print(f"{index}. Name: {contact['name']}")
        print(f"   Phone: {contact['phone']}")
        print(f"   Email: {contact['email']}")
        print()


