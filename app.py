from flask import Flask, render_template, request, jsonify

app = Flask(__name__)
bookings = []
app.secret_key = "ticket_booking_secret"

# ---------------- HOME PAGE ----------------
@app.route("/")
def home():
    return render_template("home.html")

# ---------------- LOGIN ----------------
@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "GET":
        return render_template("login.html")

    username = request.form.get("username")
    password = request.form.get("password")

    return f"Welcome {username}"

# ---------------- REGISTER ----------------
@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "GET":
        return render_template("register.html")

    username = request.form.get("username")
    password = request.form.get("password")

    return f"Registered successfully {username}"

# ---------------- BOOKING ----------------
@app.route("/booking", methods=["GET", "POST"])
def booking():
    if request.method == "GET":
        return render_template("booking.html")

    name = request.form.get("name")
    age = request.form.get("age")
    gender = request.form.get("gender")
    train = request.form.get("train")
    date = request.form.get("date")

    bookings.append({
        "name": name,
        "age": age,
        "gender": gender,
        "train": train,
         "date": date
    })

    return render_template("success.html", name=name)

# ---------------- MY BOOKINGS ----------------
@app.route("/mybookings")
def mybookings():
    return render_template("mybookings.html", bookings=bookings)

# ---------------- SEARCH ----------------
@app.route("/search", methods=["GET", "POST"])
def search():
    if request.method == "GET":
        return render_template("search.html")

    source = request.form.get("source")
    destination = request.form.get("destination")
    date = request.form.get("date")

    return f"Searching tickets from {source} to {destination} on {date}"

# ---------------- SUCCESS ----------------
@app.route("/success")
def success():
    return render_template("success.html")

# ---------------- CHATBOT PAGE ----------------
@app.route("/chatbot")
def chatbot():
    return render_template("chatbot.html")

# ---------------- CHAT API ----------------
@app.route("/chat", methods=["POST"])
def chat():

    user_message = request.json["message"].lower()

    if "hello" in user_message or "hi" in user_message:
        reply = "Hello! Welcome to Online Ticket Booking."

    elif "book" in user_message:
        reply = "To book a ticket, go to the Booking page and enter your travel details."

    elif "cancel" in user_message:
        reply = "You can cancel tickets from the My Bookings page."

    elif "price" in user_message or "fare" in user_message:
        reply = "Ticket prices depend on the selected route and class."

    elif "search" in user_message:
        reply = "Use the Search page to find available tickets."

    elif "payment" in user_message:
        reply = "Payments can be made using UPI, Debit Card, Credit Card, or Net Banking."

    elif "booking status" in user_message:
        reply = "You can check booking status in My Bookings."

    elif "refund" in user_message:
        reply = "Refunds are processed after ticket cancellation."

    elif "thank" in user_message:
        reply = "You're welcome! Have a great day."

    else:
        reply = "I can help with ticket booking, cancellation, payment, refund, and booking status."

    return jsonify({"reply": reply})

# ---------------- RUN APP ----------------
import os

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)