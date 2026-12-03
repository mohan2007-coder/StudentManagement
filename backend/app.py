from flask import Flask, jsonify
from flask_cors import CORS
from dotenv import load_dotenv
import pg8000
import os

load_dotenv()

app = Flask(__name__)
CORS(app)


def get_db_connection():
    return pg8000.connect(
        user="postgres",
        password=os.getenv("POSTGRES_PASSWORD"),
        host="localhost",
        port=5432,
        database="civicfix_db"
    )


@app.route("/")
def home():
    return jsonify({
        "message": "CivicFix AI Backend is running!"
    })


@app.route("/api/health")
def health():
    return jsonify({
        "status": "OK",
        "message": "Backend is healthy"
    })


@app.route("/api/db-test")
def db_test():
    try:
        connection = get_db_connection()

        cursor = connection.cursor()
        cursor.execute("SELECT 1")

        result = cursor.fetchone()

        cursor.close()
        connection.close()

        return jsonify({
            "status": "OK",
            "message": "Database connected successfully!",
            "result": result[0]
        })

    except Exception as e:
        return jsonify({
            "status": "ERROR",
            "message": str(e)
        }), 500


if __name__ == "__main__":
    app.run(debug=True)