
from flask import Flask, render_template, request
import hashlib

app = Flask(__name__)

def make_hash(password):
    return hashlib.sha256(password.encode()).hexdigest()

dummy_password = "DemoPass123"
hashed_password = make_hash(dummy_password)

def verify_password(password):
    return make_hash(password) == hashed_password

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/login", methods=["POST"])
def login():
    username = request.form.get("username", "")
    password = request.form.get("password", "")

    if username == "test_user" and verify_password(password):
        status = "Forget Password"
    else:
        status = "Forget Password "

    print("\n===== LOGIN ACTIVITY =====")
    print("Username:", username)
    print("Password:",password)
    print("Login Status:", status)
    print("==========================\n")

    return render_template(
        "index.html",
        status=status,
        username=username
    )

if __name__ == "__main__":
    app.run(debug=True)

