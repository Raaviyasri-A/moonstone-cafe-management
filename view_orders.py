import sqlite3

conn = sqlite3.connect("restaurant.db")

cursor = conn.cursor()

cursor.execute("SELECT * FROM orders")

orders = cursor.fetchall()

print("\n===================================")
print("         CUSTOMER ORDERS")
print("===================================\n")

for order in orders:

    print("Order ID      :", order[0])
    print("Customer Name :", order[1])
    print("Food Item     :", order[2])
    print("Quantity      :", order[3])
    print("Total Amount  : Rs.", order[4])

    print("-----------------------------------")

conn.close()