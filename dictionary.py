restaurant_menu = {}

def manager_menu():
    while True:
        print("\n--- Manager Menu ---")
        print("1. Add Food Item")
        print("2. View Menu")
        print("3. Back")
        choice = input("Enter choice: ")

        if choice == "1":
            item = input("Enter food item name: ")
            price = float(input("Enter price: "))
            restaurant_menu[item] = price
            print(f"{item} added with price {price}")
        elif choice == "2":
            print("\n--- Current Menu ---")
            for item, price in restaurant_menu.items():
                print(f"{item}: ₹{price}")
        elif choice == "3":
            break
        else:
            print("Invalid choice!")

def customer_menu():    
    bill = 0
    while True:
        print("\n--- Customer Menu ---")
        print("1. View Menu")
        print("2. Order Item")
        print("3. Generate Bill")
        print("4. Back")
        choice = input("Enter choice: ")

        if choice == "1":
            print("\n--- Menu ---")
            for item, price in restaurant_menu.items():
                print(f"{item}: ₹{price}")
        elif choice == "2":
            item = input("Enter food item name: ")
            if item in restaurant_menu:
                qty = int(input("Enter quantity: "))
                bill += restaurant_menu[item] * qty
                print(f"Added {qty} x {item} to order.")
            else:
                print("Item not found!")
        elif choice == "3":
            print(f"\nTotal Bill: ₹{bill}")
        elif choice == "4":
            break
        else:
            print("Invalid choice!")

def main_menu():
    while True:
        print("\n--- Jay Bhavani Restaurant ---")
        print("1. Manager")
        print("2. Customer")
        print("3. Exit")
        choice = input("Enter choice: ")

        if choice == "1":
            manager_menu()
        elif choice == "2":
            customer_menu()
        elif choice == "3":
            print("Thank you! Visit again.")
            break
        else:
            print("Invalid choice!")

# Run the program
main_menu()