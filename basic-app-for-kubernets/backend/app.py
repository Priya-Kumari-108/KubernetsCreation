from flask import Flask, jsonify, request
from connections import collection
from flask_cors import CORS
from datetime import datetime
from bson import ObjectId
import os


def convert_objectid(data):
    if "_id" in data:
        data["_id"] = str(data["_id"])
    return data

# 1️⃣ Create Flask app FIRST
app = Flask(__name__)
CORS(app)


# 2️⃣ Status API
@app.route("/api/status", methods=["GET"])
def status():
    return jsonify({
        "service": "Flask Backend",
        "status": "Running",
        "message": "DevOps backend is healthy",
        "tools": ["Docker", "CI/CD", "AWS", "Kubernetes"]
    })

# 3️⃣ Store data API
@app.route("/api/store", methods=["POST"])
def store_data():
    data = request.get_json()

    if not data:
        return jsonify({"error": "No data received"}), 400

    data["timestamp"] = datetime.now().isoformat()

    result = collection.insert_one(data)
    
    data["_id"] = str(result.inserted_id)
    
    return jsonify({
        "message": "Data stored successfully in MongoDB",
        "id": str(result.inserted_id),
        "data": data
    }), 201

# 4️⃣ Get stored data API
@app.route("/api/data", methods=["GET"])
def get_data():
    docs = list(collection.find())

    for d in docs:
        d["_id"] = str(d["_id"])

    return jsonify(docs)


# 5️⃣ Run app LAST
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
