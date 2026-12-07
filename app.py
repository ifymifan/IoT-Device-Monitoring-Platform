from flask import Flask, jsonify
from database import get_connection

app = Flask(__name__)

@app.route("/devices")
def devices():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM devices")
    data = cursor.fetchall()

    return jsonify(data)

if __name__ == "__main__":
    app.run(debug=True)