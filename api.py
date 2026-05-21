from flask import Flask, request
import sqlite3

app = Flask(__name__)


# HOME API
@app.route("/")
def home():

    return "Moonstone Cafe API Running Successfully"


# GET MENU API
@app.route("/menu")
def menu():

    conn = sqlite3.connect("restaurant.db")

    cursor = conn.cursor()

    cursor.execute("SELECT * FROM menu")

    data = cursor.fetchall()

    result = []

    for item in data:

        food = {
            "id": item[0],
            "name": item[1],
            "category": item[2],
            "price": item[3]
        }

        result.append(food)

    conn.close()

    return result


# POST API
@app.route("/add-menu", methods=["POST"])
def add_menu():

    data = request.json

    name = data["name"]
    category = data["category"]
    price = data["price"]

    conn = sqlite3.connect("restaurant.db")

    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO menu (name, category, price)
        VALUES (?, ?, ?)
        """,
        (name, category, price)
    )

    conn.commit()

    conn.close()

    return {
        "message": "Food Item Added Successfully"
    }


app.run(debug=True)