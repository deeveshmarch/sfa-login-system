print("App is starting...")

from flask import Flask, request, render_template_string
import json
import os

app = Flask(__name__)

DATA_FILE = "users.json"

# Load users from file
def load_users():
    if not os.path.exists(DATA_FILE):
        return {}
    with open(DATA_FILE, "r") as f:
        return json.load(f)

# Save users to file
def save_users(users):
    with open(DATA_FILE, "w") as f:
        json.dump(users, f)

# LOGIN PAGE
login_page = """
<h2>SFA Login System</h2>
<form method="post">
    Username: <input name="username"><br><br>
    Password: <input type="password" name="password"><br><br>
    <input type="submit" value="Login">
</form>

<p>{{message}}</p>

<a href="/register">Create Account</a>
"""

# REGISTER PAGE
register_page = """
<h2>Create Account</h2>
<form method="post">
    Username: <input name="username"><br><br>
    Password: <input type="password" name="password"><br><br>
    <input type="submit" value="Register">
</form>

<p>{{message}}</p>

<a href="/">Back to Login</a>
"""

# LOGIN ROUTE
@app.route("/", methods=["GET", "POST"])
def login():
    message = ""
    users = load_users()

    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        if username in users and users[username] == password:
            message = "Login Successful ✅"
        else:
            message = "Invalid Credentials ❌"

    return render_template_string(login_page, message=message)

# REGISTER ROUTE
@app.route("/register", methods=["GET", "POST"])
def register():
    message = ""
    users = load_users()

    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        if username in users:
            message = "User already exists ❌"
        else:
            users[username] = password
            save_users(users)
            message = "Account created successfully ✅"

    return render_template_string(register_page, message=message)

# RUN SERVER
if __name__ == "__main__":
    print("Starting Flask server...")
    app.run()