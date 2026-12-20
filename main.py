import json

# EVENT INFORMATION
EVENT_NAME = "New Year Celebration"
EVENT_DATE = "December 25, 2026"
EVENT_TIME = "16:00"
EVENT_LOCATION = "InVisionU"
DATA_FILE = "guests.json"

# GUEST LIST
guests = []


# 1. SHOW EVENT INFORMATION
def show_event_info():
    print("\n========================================")
    print("       NEW YEAR AT INVISIONU")
    print("========================================")
    print(f"Event: {EVENT_NAME}")
    print(f"Date: {EVENT_DATE}")
    print(f"Time: {EVENT_TIME}")
    print(f"Location: {EVENT_LOCATION}")
    print("Audience: All students and teachers")
    print("========================================")


# 2. LOAD GUESTS FROM JSON FILE
def load_guests():
    global guests

    try:
        with open(DATA_FILE, "r", encoding="utf-8") as file:
            guests = json.load(file)
    except FileNotFoundError:
        guests = []
    except json.JSONDecodeError:
        print("Warning: Guest data file is damaged.")
        guests = []


# 3. SAVE GUESTS TO JSON FILE
def save_guests():
    with open(DATA_FILE, "w", encoding="utf-8") as file:
        json.dump(guests, file, indent=4, ensure_ascii=False)


# 4. GET NON-EMPTY INPUT
def get_required_input(message):
    while True:
        value = input(message).strip()

        if value:
            return value

        print("This field cannot be empty. Try again.")


# 5. CHECK EMAIL FORMAT
def is_valid_email(email):
    return "@" in email and "." in email.split("@")[-1]


# 6. CHECK PHONE NUMBER
def is_valid_phone(phone):
    digits = ""

    for character in phone:
        if character.isdigit():
            digits += character

    return 10 <= len(digits) <= 15


# 7. REGISTER A NEW GUEST
def register_guest():
    print("\n--- GUEST REGISTRATION ---")

    first_name = get_required_input("First name: ").title()
    last_name = get_required_input("Last name: ").title()

    while True:
        phone = get_required_input("Phone number: ")

        if not is_valid_phone(phone):
            print("Please enter a valid phone number.")
            continue

        phone_exists = False

        for guest in guests:
            if guest["phone"] == phone:
                phone_exists = True
                break

        if phone_exists:
            print("This phone number is already registered.")
        else:
            break

    while True:
        email = get_required_input("Email: ").lower()

        if not is_valid_email(email):
            print("Please enter a valid email address.")
            continue

        email_exists = False

        for guest in guests:
            if guest["email"] == email:
                email_exists = True
                break

        if email_exists:
            print("This email is already registered.")
        else:
            break

    while True:
        role = get_required_input("Role (Student/Teacher): ").lower()

        if role in ["student", "teacher"]:
            role = role.title()
            break

        print("Please enter Student or Teacher.")

    new_id = 1

    for guest in guests:
        if guest["id"] >= new_id:
            new_id = guest["id"] + 1

    new_guest = {
        "id": new_id,
        "first_name": first_name,
        "last_name": last_name,
        "phone": phone,
        "email": email,
        "role": role,
        "status": "Not arrived"
    }

    guests.append(new_guest)
    save_guests()

    print("\nGuest successfully registered!")
    print(f"Guest ID: {new_id}")


# 8. VIEW ALL GUESTS
def view_guests():
    print("\n--- REGISTERED GUESTS ---")

    if not guests:
        print("No guests registered yet.")
        return

    for guest in guests:
        print("----------------------------------------")
        print(f"ID: {guest['id']}")
        print(f"Name: {guest['first_name']} {guest['last_name']}")
        print(f"Phone: {guest['phone']}")
        print(f"Email: {guest['email']}")
        print(f"Role: {guest['role']}")
        print(f"Status: {guest['status']}")

    print("----------------------------------------")


# 9. SEARCH FOR A GUEST
def search_guest():
    print("\n--- SEARCH GUEST ---")

    query = get_required_input(
        "Enter name, phone number or email: "
    ).lower()

    found_guests = []

    for guest in guests:
        full_name = (
            guest["first_name"] + " " + guest["last_name"]
        ).lower()

        if (
            query in full_name
            or query in guest["phone"].lower()
            or query in guest["email"].lower()
        ):
            found_guests.append(guest)

    if not found_guests:
        print("No matching guests found.")
        return

    for guest in found_guests:
        print("----------------------------------------")
        print(f"ID: {guest['id']}")
        print(f"Name: {guest['first_name']} {guest['last_name']}")
        print(f"Phone: {guest['phone']}")
        print(f"Email: {guest['email']}")
        print(f"Role: {guest['role']}")
        print(f"Status: {guest['status']}")


# 10. EDIT GUEST INFORMATION
def edit_guest():
    print("\n--- EDIT GUEST ---")

    try:
        guest_id = int(input("Enter guest ID: "))
    except ValueError:
        print("Please enter a valid number.")
        return

    for guest in guests:
        if guest["id"] == guest_id:
            print("Leave a field empty to keep its current value.")

            first_name = input(
                f"First name ({guest['first_name']}): "
            ).strip()

            last_name = input(
                f"Last name ({guest['last_name']}): "
            ).strip()

            phone = input(
                f"Phone ({guest['phone']}): "
            ).strip()

            email = input(
                f"Email ({guest['email']}): "
            ).strip()

            if first_name:
                guest["first_name"] = first_name.title()

            if last_name:
                guest["last_name"] = last_name.title()

            if phone:
                if not is_valid_phone(phone):
                    print("Invalid phone number. Phone was not changed.")
                elif any(
                    other["phone"] == phone and other["id"] != guest_id
                    for other in guests
                ):
                    print("This phone is already used by another guest.")
                else:
                    guest["phone"] = phone

            if email:
                email = email.lower()

                if not is_valid_email(email):
                    print("Invalid email. Email was not changed.")
                elif any(
                    other["email"] == email and other["id"] != guest_id
                    for other in guests
                ):
                    print("This email is already used by another guest.")
                else:
                    guest["email"] = email

            save_guests()
            print("Guest information updated!")
            return

    print("Guest not found.")


# 11. DELETE A GUEST
def delete_guest():
    print("\n--- DELETE GUEST ---")

    try:
        guest_id = int(input("Enter guest ID: "))
    except ValueError:
        print("Please enter a valid number.")
        return

    for guest in guests:
        if guest["id"] == guest_id:
            confirmation = input(
                f"Delete {guest['first_name']} {guest['last_name']}? (yes/no): "
            ).lower()

            if confirmation == "yes":
                guests.remove(guest)
                save_guests()
                print("Guest deleted successfully.")
            else:
                print("Deletion cancelled.")

            return

    print("Guest not found.")


# 12. CHECK IN A GUEST
def check_in_guest():
    print("\n--- GUEST CHECK-IN ---")

    try:
        guest_id = int(input("Enter guest ID: "))
    except ValueError:
        print("Please enter a valid number.")
        return

    for guest in guests:
        if guest["id"] == guest_id:
            if guest["status"] == "Arrived":
                print("This guest has already checked in.")
            else:
                guest["status"] = "Arrived"
                save_guests()
                print(
                    f"{guest['first_name']} {guest['last_name']} "
                    "has successfully checked in!"
                )

            return

    print("Guest not found.")


# 13. EVENT STATISTICS
def show_statistics():
    total_guests = len(guests)
    students = 0
    teachers = 0
    arrived = 0
    not_arrived = 0

    for guest in guests:
        if guest["role"] == "Student":
            students += 1
        elif guest["role"] == "Teacher":
            teachers += 1

        if guest["status"] == "Arrived":
            arrived += 1
        else:
            not_arrived += 1

    print("\n--- EVENT STATISTICS ---")
    print(f"Total registered guests: {total_guests}")
    print(f"Students: {students}")
    print(f"Teachers: {teachers}")
    print(f"Arrived: {arrived}")
    print(f"Not arrived: {not_arrived}")


# 14. MAIN MENU
def main():
    load_guests()
    show_event_info()

    while True:
        print("\n========== MAIN MENU ==========")
        print("1. Register a new guest")
        print("2. View all guests")
        print("3. Search for a guest")
        print("4. Edit guest information")
        print("5. Delete a guest")
        print("6. Check in a guest")
        print("7. View event statistics")
        print("8. Exit")
        print("===============================")

        choice = input("Choose an option (1-8): ").strip()

        if choice == "1":
            register_guest()
        elif choice == "2":
            view_guests()
        elif choice == "3":
            search_guest()
        elif choice == "4":
            edit_guest()
        elif choice == "5":
            delete_guest()
        elif choice == "6":
            check_in_guest()
        elif choice == "7":
            show_statistics()
        elif choice == "8":
            print("Thank you for using Event Guest List Manager!")
            break
        else:
            print("Invalid choice. Please select a number from 1 to 8.")


# START THE PROGRAM
if __name__ == "__main__":
    main()
