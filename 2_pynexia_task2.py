import json
import os
from typing import Dict, List

DATA_FILE = "contacts.json"


def load_contacts() -> List[Dict[str, str]]:
    if not os.path.exists(DATA_FILE):
        return []
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as file:
            data = json.load(file)
            return data if isinstance(data, list) else []
    except (json.JSONDecodeError, OSError):
        return []


def save_contacts(contacts: List[Dict[str, str]]) -> None:
    with open(DATA_FILE, "w", encoding="utf-8") as file:
        json.dump(contacts, file, indent=2)


def add_contact(contacts: List[Dict[str, str]]) -> None:
    name = input("Name: ").strip()
    phone = input("Phone: ").strip()
    email = input("Email: ").strip()
    address = input("Address: ").strip()

    if not name or not phone:
        print("Name and phone number are required.")
        return

    contacts.append({
        "name": name,
        "phone": phone,
        "email": email,
        "address": address,
    })
    contacts.sort(key=lambda item: item["name"].lower())
    save_contacts(contacts)
    print(f"Saved '{name}' to your contact book.")


def view_contacts(contacts: List[Dict[str, str]]) -> None:
    if not contacts:
        print("Your contact book is empty.")
        return

    print("\n--- Contacts (Sorted A-Z) ---")
    for idx, c in enumerate(contacts, start=1):
        print(f"{idx}. {c['name']} | 📞 {c['phone']} | ✉️ {c['email']} | 📍 {c['address']}")


def search_contacts(contacts: List[Dict[str, str]]) -> None:
    query = input("Search by name or phone: ").strip().lower()
    if not query:
        print("Please enter a search term.")
        return

    matches = [
        c for c in contacts
        if query in c["name"].lower() or query in c["phone"].lower()
    ]
    if not matches:
        print("No matching contacts found.")
        return

    print(f"\nFound {len(matches)} match(es):")
    for c in matches:
        print(f"- {c['name']} | {c['phone']} | {c['email']} | {c['address']}")


def update_contact(contacts: List[Dict[str, str]]) -> None:
    view_contacts(contacts)
    if not contacts:
        return

    try:
        idx = int(input("Enter contact number to edit: ")) - 1
        if idx < 0 or idx >= len(contacts):
            print("Invalid selection.")
            return
    except ValueError:
        print("Please enter a valid number.")
        return

    target = contacts[idx]
    print("Leave a field blank to keep its current value.")
    target["name"] = input(f"Name [{target['name']}]: ").strip() or target["name"]
    target["phone"] = input(f"Phone [{target['phone']}]: ").strip() or target["phone"]
    target["email"] = input(f"Email [{target['email']}]: ").strip() or target["email"]
    target["address"] = input(f"Address [{target['address']}]: ").strip() or target["address"]

    contacts.sort(key=lambda item: item["name"].lower())
    save_contacts(contacts)
    print("Contact updated.")


def delete_contact(contacts: List[Dict[str, str]]) -> None:
    view_contacts(contacts)
    if not contacts:
        return

    try:
        idx = int(input("Enter contact number to delete: ")) - 1
        if idx < 0 or idx >= len(contacts):
            print("Invalid selection.")
            return
    except ValueError:
        print("Please enter a valid number.")
        return

    removed = contacts.pop(idx)
    save_contacts(contacts)
    print(f"Removed '{removed['name']}'.")


def main() -> None:
    contacts = load_contacts()
    while True:
        print("\n=== Contact Book ===")
        print("1. Add Contact")
        print("2. View All Contacts")
        print("3. Search Contact")
        print("4. Edit Contact")
        print("5. Delete Contact")
        print("6. Exit")

        choice = input("Choose an option (1-6): ").strip()
        if choice == "1":
            add_contact(contacts)
        elif choice == "2":
            view_contacts(contacts)
        elif choice == "3":
            search_contacts(contacts)
        elif choice == "4":
            update_contact(contacts)
        elif choice == "5":
            delete_contact(contacts)
        elif choice == "6":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Try 1 to 6.")


if __name__ == "__main__":
    main()