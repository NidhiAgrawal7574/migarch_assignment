from flask import Flask, request, jsonify
from db import get_db_connection
from werkzeug.security import generate_password_hash, check_password_hash
import re

app = Flask(__name__)

def is_valid_email(email):
    return re.match(r"[^@]+@[^@]+\.[^@]+", email)

#
@app.route("/")
def home():
    return jsonify({
        "message": "Flask user management API is working",
        "endpoints": {
            "POST /users": "to add new user",
            "GET /users": "to get all users",
            "GET /users/<id>": "to get user by id",
            "POST /login": "to login user"
        }
    })


#to add user:-
@app.route("/users", methods=["POST"])
def add_user():
    data = request.json

    if not data.get("name") or not data.get("email") or not data.get("password"):
        return jsonify({"error": "name,email and password are required"}), 400

    if not data or not is_valid_email(data.get("email")):
        return jsonify ({"error": "Invalid email"}), 400
        
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True) 

    cursor.execute("select id from users where email=%s", (data["email"],))  
    if cursor.fetchone():
        return jsonify({"error": "email already exists"}), 409

    hashed_password = generate_password_hash(data["password"])

    cursor.execute(
        "insert into users (name,email,password) values (%s, %s, %s)",
        (data["name"], data["email"], hashed_password)
    )  
    conn.commit()


    return jsonify({"message": "users created successfully"}), 201

#to get all users:-

@app.route("/users",methods=["GET"])
def get_users():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("select id, name, email, created_at from users")
    users = cursor.fetchall()
    return jsonify(users)

#to get users details by id:-

@app.route("/users/<int:user_id>", methods=["GET"])
def get_user(user_id):

    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute(
       "select id,name,email,created_at from users where id=%s",
       (user_id,)
    )
    user = cursor.fetchone()

    if not user:
        return jsonify({"error": "user not found"}), 404

    return jsonify(user), 200

#login api:-

@app.route("/login", methods=["POST"])
def login():
        data = request.json

        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute(
            "select * from users where email=%s",
            (data["email"],)
        )
        user = cursor.fetchone()

        if not user or not check_password_hash(user["password"], data["password"]):
            return jsonify({"error": "invalid credentials"}), 401

        return jsonify({"message": "login successful"}), 200

if __name__ == "__main__":
    app.run(debug=True)    