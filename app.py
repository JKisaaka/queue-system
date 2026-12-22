from flask import Flask, redirect, url_for

import database

app = Flask(__name__)
database.init_db()


@app.route("/")
def home():
    return """
        <h1>Welcome</h1>
        <form action="/take" method="post">
            <button type="submit">Take a ticket</button>
        </form>
    """


@app.route("/take", methods=["POST"])
def take():
    number = database.add_ticket()
    return redirect(url_for("ticket", number=number))


@app.route("/ticket/<int:number>")
def ticket(number):
    return f"<h1>Your ticket number is {number}</h1><a href='/'>Back</a>"

@app.route("/staff")
def staff():
    number = database.get_serving()
    return f"""
        <h1>Now serving: {number or "nobody"}</h1>
        <form action="/next" method="post">
            <button type="submit">Call next</button>
        </form>
    """


@app.route("/next", methods=["POST"])
def next_ticket():
    database.call_next()
    return redirect(url_for("staff"))

@app.route("/display")
def display():
    number = database.get_serving()
    return f"""
        <meta http-equiv="refresh" content="3">
        <h1>Now serving</h1>
        <h1 style="font-size: 120px">{number or "-"}</h1>
    """
if __name__ == "__main__":
    app.run(debug=True)