import sqlite3

# Database Connection
conn = sqlite3.connect("restaurant.db")
cursor = conn.cursor()

# Create Table
cursor.execute("""
CREATE TABLE IF NOT EXISTS menu (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    category TEXT,
    price REAL
)
""")

conn.commit()


# Function to Show Menu
def show_menu():

    cursor.execute("SELECT * FROM menu")

    data = cursor.fetchall()

    print("\n===================================")
    print("        Moonstone Cafe Menu")
    print("===================================\n")

    for item in data:
        print("ID       :", item[0])
        print("Food     :", item[1])
        print("Category :", item[2])
        print("Price    : Rs.", item[3])
        print("-----------------------------------")


# Function to Add Food Item
def add_food():

    name = input("Enter food name: ")
    category = input("Enter category: ")
    price = float(input("Enter price: "))

    cursor.execute(
        "INSERT INTO menu (name, category, price) VALUES (?, ?, ?)",
        (name, category, price)
    )

    conn.commit()

    print("\nFood Item Added Successfully")


# Function to Update Food Item
def update_food():

    food_id = int(input("Enter Food ID to update: "))

    new_price = float(input("Enter new price: "))

    cursor.execute(
        "UPDATE menu SET price = ? WHERE id = ?",
        (new_price, food_id)
    )

    conn.commit()

    print("\nFood Item Updated Successfully")


# Function to Delete Food Item
def delete_food():

    food_id = int(input("Enter Food ID to delete: "))

    cursor.execute(
        "DELETE FROM menu WHERE id = ?",
        (food_id,)
    )

    conn.commit()

    print("\nFood Item Deleted Successfully")


# Main Program Loop
while True:

    print("\n===================================")
    print("      Moonstone Cafe System")
    print("===================================")

    print("1. Show Menu")
    print("2. Add Food Item")
    print("3. Update Food Item")
    print("4. Delete Food Item")
    print("5. Exit")

    choice = input("\nEnter your choice: ")

    if choice == "1":
        show_menu()

    elif choice == "2":
        add_food()

    elif choice == "3":
        update_food()

    elif choice == "4":
        delete_food()

    elif choice == "5":
        print("\nThank You!")
        break

    else:
        print("\nInvalid Choice")

# Close Database
conn.close()