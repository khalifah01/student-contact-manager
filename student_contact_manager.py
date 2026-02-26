# Student Contact Manager

contacts = {}
emails = set()
phones = set()


def add_contact():
    unique_id = input("Enter Unique ID (Student ID or Email): ").strip()

    if unique_id in contacts:
        print("❌ Contact with this ID already exists.")
        return

    full_name = input("Enter Full Name: ").strip()
    email = input("Enter Email: ").strip()

    if "@" not in email or "." not in email:
        print("❌ Invalid email format.")
        return

    phone = input("Enter Phone Number: ").strip()

    valid_roles = {"Student", "Parent", "Teacher"}
    role = input("Enter Role (Student/Parent/Teacher): ").strip().title()

    if role not in valid_roles:
        print("❌ Invalid role. Please enter Student, Parent, or Teacher.")
        return

    if email in emails:
        print("❌ This email already exists.")
        return

    if phone in phones:
        print("❌ This phone number already exists.")
        return

    contacts[unique_id] = {
        "full_name": full_name,
        "email": email,
        "phone": phone,
        "role": role
    }

    emails.add(email)
    phones.add(phone)

    print("✅ Contact added successfully.")


def update_contact():
    unique_id = input("Enter ID to update: ").strip()

    if unique_id not in contacts:
        print("❌ Contact not found.")
        return

    contact = contacts[unique_id]

    new_email = input("Enter new Email (leave blank to keep current): ").strip()
    new_phone = input("Enter new Phone (leave blank to keep current): ").strip()

    if new_email:
        if new_email in emails and new_email != contact["email"]:
            print("❌ Email already exists.")
            return
        emails.discard(contact["email"])
        emails.add(new_email)
        contact["email"] = new_email

    if new_phone:
        if new_phone in phones and new_phone != contact["phone"]:
            print("❌ Phone number already exists.")
            return
        phones.discard(contact["phone"])
        phones.add(new_phone)
        contact["phone"] = new_phone

    print("✅ Contact updated successfully.")


def delete_contact():
    unique_id = input("Enter ID to delete: ").strip()

    if unique_id not in contacts:
        print("❌ Contact not found.")
        return

    contact = contacts.pop(unique_id)
    emails.discard(contact["email"])
    phones.discard(contact["phone"])

    print("✅ Contact deleted successfully.")


def search_contact():
    unique_id = input("Enter ID to search: ").strip()

    if unique_id in contacts:
        contact = contacts[unique_id]
        print("\nContact Details:")
        for key, value in contact.items():
            print(f"{key.capitalize()}: {value}")
    else:
        print("❌ Contact not found.")


def list_contacts():
    if not contacts:
        print("No contacts available.")
        return

    print("\nAll Contacts:")
    for uid, details in contacts.items():
        print(f"\nID: {uid}")
        for key, value in details.items():
            print(f"{key.capitalize()}: {value}")


def main():
    while True:
        print("\n--- Student Contact Manager ---")
        print("1. Add Contact")
        print("2. Update Contact")
        print("3. Delete Contact")
        print("4. Search Contact")
        print("5. List All Contacts")
        print("6. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            add_contact()
        elif choice == "2":
            update_contact()
        elif choice == "3":
            delete_contact()
        elif choice == "4":
            search_contact()
        elif choice == "5":
            list_contacts()
        elif choice == "6":
            print("Exiting program...")
            break
        else:
            print("Invalid option. Try again.")


if __name__ == "__main__":
    main()