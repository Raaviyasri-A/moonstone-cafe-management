import sqlite3

# Database Connection
conn = sqlite3.connect("restaurant.db")

cursor = conn.cursor()

print("\n===================================")
print("     Moonstone Cafe Analytics")
print("===================================\n")


# TOTAL ORDERS
cursor.execute("SELECT COUNT(*) FROM orders")

total_orders = cursor.fetchone()[0]

print("Total Orders :", total_orders)


# TOTAL REVENUE
cursor.execute("SELECT SUM(total) FROM orders")

revenue = cursor.fetchone()[0]

if revenue is None:
    revenue = 0

print("Total Revenue : Rs.", revenue)


# MOST SOLD ITEM
cursor.execute("""
SELECT food_item, COUNT(food_item)
FROM orders
GROUP BY food_item
ORDER BY COUNT(food_item) DESC
LIMIT 1
""")

most_sold = cursor.fetchone()

if most_sold:

    print("Most Sold Item :", most_sold[0])
    print("Times Ordered  :", most_sold[1])

else:

    print("No Orders Found")


print("\n===================================")

# Close Connection
conn.close()