import sqlite3

# Database Connection
conn = sqlite3.connect("restaurant.db")

cursor = conn.cursor()

# Create Orders Table
cursor.execute("""
CREATE TABLE IF NOT EXISTS orders (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    customer_name TEXT,
    food_item TEXT,
    quantity INTEGER,
    total REAL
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
        print(item[0], ".", item[1], "-", item[2], "- Rs.", item[3])


# Main Program
print("\n===================================")
print("      Welcome to Moonstone Cafe")
print("===================================")

customer_name = input("\nEnter Customer Name: ")

show_menu()

food_id = int(input("\nEnter Food ID: "))

quantity = int(input("Enter Quantity: "))

# Fetch Food Details
cursor.execute(
    "SELECT * FROM menu WHERE id = ?",
    (food_id,)
)

food = cursor.fetchone()

# Check Food Exists
if food:

    food_name = food[1]
    food_price = food[3]

    subtotal = food_price * quantity

    gst = subtotal * 0.05

    final_amount = subtotal + gst

    # Save Order in Database
    cursor.execute(
        """
        INSERT INTO orders
        (customer_name, food_item, quantity, total)
        VALUES (?, ?, ?, ?)
        """,
        (customer_name, food_name, quantity, final_amount)
    )

    conn.commit()

    # BILL
    print("\n===================================")
    print("              BILL")
    print("===================================")

    print("Customer   :", customer_name)
    print("Food Item  :", food_name)
    print("Price      : Rs.", food_price)
    print("Quantity   :", quantity)

    print("-----------------------------------")

    print("Subtotal   : Rs.", subtotal)
    print("GST (5%)   : Rs.", gst)

    print("-----------------------------------")

    print("Final Amt  : Rs.", final_amount)

    print("\nOrder Saved Successfully!")

    print("\nThank You for Visiting!")
    print("        Moonstone Cafe")

else:

    print("\nInvalid Food ID")

# Close Connection
conn.close()