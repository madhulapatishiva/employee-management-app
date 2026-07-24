from flask import Flask, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)
employees = [
    {
        "id": 1,
        "name": "John",
        "department": "IT",
        "salary": 50000
    },
    {
        "id": 2,
        "name": "Alice",
        "department": "HR",
        "salary": 45000
    },
    {
        "id": 3,
        "name": "David",
        "department": "Finance",
        "salary": 55000
    }
]

@app.route("/")
def home():
    return "Employee Management API is Running"

@app.route("/employees")
def get_employees():
    return jsonify(employees)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
