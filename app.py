from flask import Flask, render_template, request, jsonify
import json
import os

app = Flask(__name__)

FILE = "usernames.json"

def load_users():
    if os.path.exists(FILE):
        with open(FILE, "r") as f:
            return json.load(f)
    return []

def save_users(users):
    with open(FILE, "w") as f:
        json.dump(users, f)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/create", methods=["POST"])
def create():
    data = request.get_json()
    username = data.get("username", "").strip()
    if not username:
        return jsonify({"message": "Please enter a username"}), 400
    users = load_users()
    if username in users:
        return jsonify({"message": "Username already taken! Try another one"})
    users.append(username)
    save_users(users)
    return jsonify({"message": f"Welcome, {username}! Your username is saved."})

@app.route("/owner")
def owner():
    users = load_users()
    return render_template("owner.html", users=users, count=len(users))

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
