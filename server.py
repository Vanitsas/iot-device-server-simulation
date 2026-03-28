from flask import Flask, request, jsonify

app = Flask(__name__)

received_data = []

@app.route("/data", methods=["POST"])
def receive_data():
    data = request.json
    received_data.append(data)
    print("Data received:", data)
    return jsonify({"status": "ok", "total_received": len(received_data)}), 200

if __name__ == "__main__":
    app.run(port=5000)