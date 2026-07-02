import json
import os

BASE_DIR = os.path.dirname(__file__)
FILE = os.path.join(BASE_DIR, "contacts.json")

with open(FILE, "r") as file:
    contacts = json.load(file)

#1
def show_contacts(contacts):
    if not contacts:
        print("No contacts found\n")
        return
    for i, contact in enumerate(contacts, start = 1):
        print(f"{i}. {contact['name']} - {contact['phone']}")
    print("\n")

#2
def add_contacts(contacts, name, phone):
    contacts.append({
        "name": name,
        "phone": phone
    })
    print("Contact added!\n")

#3
def delete_contacts(contacts, contact_number):
    del contacts[contact_number - 1]
    print("Contact deleted!\n")

#4
def search_contacts(contacts, keyword):
    search_results = []

    for contact in contacts:
        if keyword.lower() in contact["name"].lower() or keyword in contact["phone"]:
            search_results.append(contact)
    return search_results

#5
def save_contacts(contacts):
    sort_contacts(contacts)
    with open(FILE, "w") as file:
        json.dump(contacts, file)

#6
def edit_contact(contacts, contact_number, new_name, new_phone):
    contacts[contact_number - 1] = {
        "name": new_name,
        "phone": new_phone
    }

def get_valid_serial_number(contacts):
    while True:
        serial_number = input("Enter serial number: ")
        if serial_number.isdigit():
            serial_number = int(serial_number)
            if serial_number == 0:
                return 0
            if 1<= serial_number <= len(contacts):
                return serial_number
        print("Invalid input!")

def get_valid_name(contacts, current_contact=None):
    while True:
        name = input("Enter name: ")
        duplicate = False
        for i, contact in enumerate(contacts, start = 1):
            if i == current_contact:
                continue
            if name.lower() == contact["name"].lower():
                duplicate = True
                break
        if duplicate:
            print("Name already exists!")
            continue
        if not name.strip():
            print("Name cannot be empty!")
            continue
        return name
        
def get_valid_phone_number(contacts, current_contact=None):
    while True:
        phone = input("Enter phone number: ")
        duplicate = False
        for i, contact in enumerate(contacts, start = 1):
            if i == current_contact:
                continue
            if phone == contact["phone"]:
                duplicate = True
                break
        if duplicate:
            print("Number already exists!")
            continue
        if not phone.strip():
            print("Phone number cannot be empty!")
            continue
        if phone.isdigit():
            return phone
        else:
            print("Invalid phone number!")

def get_valid_keyword():
    while True:
        keyword = input("Enter keyword: ")
        if not keyword.strip():
            print("Keyword cannot be empty!")
        else:
            return keyword
        
def sort_contacts(contacts):
    contacts.sort(key=lambda contact: contact["name"].lower())
    # return sorted(contacts, key=lambda contact: contact["name"].lower())

def menu_system():
    menu = "1. Show contacts\n" "2. Add contact\n" "3. Delete contact\n" "4. Search contacts\n" "5. Save contacts\n" "6. Edit contact\n" "0. Exit\n"
    while True:
        print(f"Total contacts: {len(contacts)}")
        print(menu)
        choice = input("Enter choice: ")
        if choice == "0":
            save_contacts(contacts)
            break
        elif choice == "1":
            show_contacts(contacts)
        elif choice =="2":
            name = get_valid_name(contacts)
            phone = get_valid_phone_number(contacts)
            add_contacts(contacts, name, phone)
            save_contacts(contacts)
        elif choice == "3":
            contact_number = get_valid_serial_number(contacts)
            if contact_number == 0:
                print("Delete cancelled!\n")
            else:
                delete_contacts(contacts, contact_number)
                save_contacts(contacts)
        elif choice == "4":
            keyword = get_valid_keyword()
            result = search_contacts(contacts, keyword)
            print("Search result:")
            show_contacts(result)
        elif choice == "5":
            save_contacts(contacts)
            print("Contacts saved!\n")
        elif choice == "6":
            contact_number = get_valid_serial_number(contacts)
            new_name = get_valid_name(contacts, contact_number)
            new_phone = get_valid_phone_number(contacts, contact_number)
            edit_contact(contacts, contact_number, new_name, new_phone)
            print("Contact edited!\n")
            save_contacts(contacts)
        else:
            print("Invalid choice!\n")

menu_system()