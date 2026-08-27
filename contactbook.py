import json

try:
    with open("contact.json", "r") as file:
        contact = json.load(file)
except:
    contact = {}

while True:
    try:
        print("1. Add contact\n2. View contacts\n3. Search contact\n4. Delete contact\n5. Quit")
        action = int(input("Select your action from 1-5: "))
    except:
        print("Enter a number!")
        continue
    if action == 5:
        print("Goodbye!")
        break

    elif action == 1:
        name = input("Input your name: ")
        phone = input("Input your phone number: ")
        contact[name] = phone
        print("contact added!")
        continue

    elif action == 2:
        for key in contact:
            print(key, ":", contact[key])
        contOrNot = int(input("Select: 1. Back. 2. Quit."))
        if contOrNot == 1:
            continue
        else:
            break

    elif action == 3:
        search = input("Type a name: ")
        if search in contact:
            print(contact[search])
        else:
            print("Contact not found")
        contOrNot = int(input("Select: 1. Back. 2. Quit."))
        if contOrNot == 1:
            continue
        else:
            break

    elif action == 4:
        contactExist = input("Enter contact to be deleted: ")
        if contactExist in contact:
            contact.pop(contactExist)
        else:
            print("Contact not found")
        contOrNot = int(input("Select: 1. Back. 2. Quit."))
        if contOrNot == 1:
            continue
        else:
            break
        
with open("contact.json", "w") as file:
    json.dump(contact, file)
