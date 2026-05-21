restaurant_name = "Moonstone Cafe"

menu = [
    {"name": "Pizza", "price": 200},
    {"name": "Burger", "price": 120},
    {"name": "Pasta", "price": 180},
    {"name": "Sandwich", "price": 90},
    {"name": "Fried Rice", "price": 150},
    {"name": "Shawarma", "price": 130}
]

print("\n===================================")
print("     Welcome to", restaurant_name)
print("===================================")

print("\n----------- MENU CARD -----------")

for item in menu:
    print(item["name"], "- Rs.", item["price"])

food_name = input("\nEnter food name: ")
quantity = int(input("Enter quantity: "))

found = False

for item in menu:

    if item["name"].lower() == food_name.lower():

        subtotal = item["price"] * quantity
        gst = subtotal * 0.05
        final_amount = subtotal + gst

        print("\n===================================")
        print("             BILL                  ")
        print("===================================")

        print("Food Item  :", item["name"])
        print("Price      : Rs.", item["price"])
        print("Quantity   :", quantity)
        print("Subtotal   : Rs.", subtotal)
        print("GST (5%)   : Rs.", gst)
        print("-----------------------------------")
        print("Final Amt  : Rs.", final_amount)
        print("-----------------------------------")
        print("\nThank You for Visiting!")
        print("   Moonstone Cafe     ")

        found = True

if not found:
    print("\nFood item not found")