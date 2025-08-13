from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# Temporary parking slot data (In real project, use MongoDB or MySQL)
slots = {
    "S1": True,
    "S2": True,
    "S3": True,
    "S4": True
}

bookings = []  # Store bookings in memory for now

@app.route("/")
def index():
    return render_template("index.html", slots=slots)

@app.route("/book/<slot_id>", methods=["GET", "POST"])
def book(slot_id):
    if request.method == "POST":
        name = request.form["name"]
        date = request.form["date"]
        time = request.form["time"]

        if slots[slot_id]:  # If slot is available
            slots[slot_id] = False  # Mark as booked
            bookings.append({
                "name": name,
                "slot": slot_id,
                "date": date,
                "time": time
            })
            return redirect(url_for("success"))
        else:
            return "Slot already booked!"

    return render_template("booking.html", slot=slot_id)

@app.route("/success")
def success():
    return render_template("success.html")

if __name__ == "__main__":
    app.run(debug=True)
