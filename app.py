from flask import Flask, render_template, request, redirect
import mysql.connector

app = Flask(__name__)

# MySQL connection
db = mysql.connector.connect(
    host="localhost",
    user="root",        # change if needed
    password="rich07pandey",        # add your MySQL password
    database="bankdb"
)
cursor = db.cursor(dictionary=True)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/create", methods=["GET", "POST"])
def create_account():
    if request.method == "POST":
        name = request.form["name"]
        balance = request.form["balance"]
        cursor.execute("INSERT INTO accounts (name, balance) VALUES (%s, %s)", (name, balance))
        db.commit()
        return redirect("/accounts")
    return render_template("create_account.html")


@app.route("/deposit", methods=["GET", "POST"])
def deposit():
    if request.method == "POST":
        acc_id = request.form["id"]
        amount = float(request.form["amount"])
        cursor.execute("UPDATE accounts SET balance = balance + %s WHERE id = %s", (amount, acc_id))
        db.commit()
        return redirect("/accounts")
    return render_template("deposit.html")


@app.route("/withdraw", methods=["GET", "POST"])
def withdraw():
    if request.method == "POST":
        acc_id = request.form["id"]
        amount = float(request.form["amount"])
        cursor.execute("UPDATE accounts SET balance = balance - %s WHERE id = %s", (amount, acc_id))
        db.commit()
        return redirect("/accounts")
    return render_template("withdraw.html")


@app.route("/accounts")
def accounts():
    cursor.execute("SELECT * FROM accounts")
    data = cursor.fetchall()
    return render_template("accounts.html", accounts=data)


if __name__ == "__main__":
    app.run(debug=True)