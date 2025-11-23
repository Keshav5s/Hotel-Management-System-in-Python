# HOTEL MANAGEMENT SYSTEM (TEXT BASED)

import datetime

rooms = {
    101: {"type": "Single", "price": 1500, "status": "Available"},
    102: {"type": "Single", "price": 1500, "status": "Available"},
    201: {"type": "Double", "price": 2500, "status": "Available"},
    202: {"type": "Double", "price": 2500, "status": "Available"},
    301: {"type": "Deluxe", "price": 4000, "status": "Available"},
}

customers = {}


def show_rooms():
    print("\n--- ROOM LIST ---")
    for room, details in rooms.items():
        print(f"Room {room}: {details['type']} | ₹{details['price']} | {details['status']}")
    print("------------------\n")


def book_room():
    show_rooms()
    room_number = int(input("Enter room number to book: "))

    if room_number not in rooms:
        print("❌ Invalid room number!")
        return

    if rooms[room_number]["status"] == "Booked":
        print("❌ Room already booked!")
        return

    name = input("Enter customer name: ")
    days = int(input("Enter number of days: "))

    total_cost = rooms[room_number]["price"] * days
    date = datetime.date.today()

    customers[room_number] = {
        "name": name,
        "days": days,
        "total_cost": total_cost,
        "date": str(date),
    }

    rooms[room_number]["status"] = "Booked"

    print(f"\n✅ Room {room_number} booked successfully!")
    print(f"Customer: {name}")
    print(f"Total Cost: ₹{total_cost}")
    print("-----------------------------\n")


def checkout():
    room_number = int(input("Enter room number to checkout: "))

    if room_number not in customers:
        print("❌ No customer found for this room!")
        return

    print("\n--- BILL RECEIPT ---")
    print(f"Customer Name: {customers[room_number]['name']}")
    print(f"Days Stayed: {customers[room_number]['days']}")
    print(f"Total Cost: ₹{customers[room_number]['total_cost']}")
    print(f"Booking Date: {customers[room_number]['date']}")
    print("--------------------")

    del customers[room_number]
    rooms[room_number]["status"] = "Available"

    print("✅ Checkout complete!\n")


def customer_list():
    if not customers:
        print("No customers currently.")
        return

    print("\n--- CURRENT CUSTOMERS ---")
    for room, info in customers.items():
        print(f"Room {room} → {info['name']} ({info['days']} days) - ₹{info['total_cost']}")
    print("-------------------------\n")


def main_menu():
    while True:
        print("\n====== HOTEL MANAGEMENT SYSTEM ======")
        print("1. Show Rooms")
        print("2. Book Room")
        print("3. Checkout")
        print("4. Customer List")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            show_rooms()
        elif choice == "2":
            book_room()
        elif choice == "3":
            checkout()
        elif choice == "4":
            customer_list()
        elif choice == "5":
            print("Thank you for using Hotel Management System!")
            break
        else:
            print("Invalid choice! Try again.")


# Run the Program
main_menu()