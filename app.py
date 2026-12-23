from flask import Flask, redirect, render_template, url_for

import database

app = Flask(__name__)
database.init_db()


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/take", methods=["POST"])
def take():
    number = database.add_ticket()
    return redirect(url_for("ticket", number=number))


@app.route("/ticket/<int:number>")
def ticket(number):
    return render_template("ticket.html", number=number)


@app.route("/staff")
def staff():
    return render_template("staff.html", number=database.get_serving())


@app.route("/next", methods=["POST"])
def next_ticket():
    database.call_next()
    return redirect(url_for("staff"))


@app.route("/display")
def display():
    return render_template("display.html", number=database.get_serving())


if __name__ == "__main__":
    app.run(debug=True)