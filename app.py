from flask import Flask, render_template, request, jsonify
import requests
from dotenv import load_dotenv
import os

load_dotenv()
OMDB_API_KEY = os.getenv("OMDB_API_KEY")

app = Flask(__name__, template_folder="templates")

# In-memory user storage (demo purposes)
users = {}

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/signup", methods=["POST"])
def signup():
    data = request.json
    name = data.get("name")
    email = data.get("email")
    password = data.get("password")
    if email in users:
        return jsonify({"status": "error", "message": "Email already registered"}), 400
    users[email] = {"name": name, "password": password}
    return jsonify({"status": "success", "message": "Account created successfully"})

@app.route("/login", methods=["POST"])
def login():
    data = request.json
    email = data.get("email")
    password = data.get("password")
    user = users.get(email)
    if user and user["password"] == password:
        return jsonify({"status": "success", "message": f"Welcome {user['name']}!"})
    return jsonify({"status": "error", "message": "Invalid email or password"}), 401

@app.route("/search", methods=["GET"])
def search_movie():
    query = request.args.get("q")
    url = f"http://www.omdbapi.com/?apikey={OMDB_API_KEY}&s={query}"
    response = requests.get(url)
    return jsonify(response.json())

if __name__ == "__main__":
    app.run(debug=True)
