# Flask User API

This is a simple Flask API.
The project demonstrates basic Flask APIs with MySQL database integration.

## Features
- Add user
- Get all users
- Get user by ID
- Login using email and password
- Passwords are stored in hashed format

## Technologies Used
- Python
- Flask
- MySQL
- mysql-connector-python

## Project Structure
   migarch_task/
   - app.py
   - db.py
   - schema.sql
   - requirements.txt
   - README.md


## Setup Steps

1. Create virtual environment
```bash
python -m venv venv
venv\Scripts\activate

2. Install required packages
   pip install -r requirements.txt

3. Setup database

    Open MySQL
    Run the queries in schema.sql

4.  Run the application
    python app.py
  The app will run on:
     http:127.0.0.1:5000

API Endpoints

POST /users
Adds a new user

GET /users
Returns all users

GET /users/<id>
Returns user details by ID

POST /login
Login using email and password

5. Testing

APIs can be tested using Postman or Thunder Client.