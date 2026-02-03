from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route("/data", methods=["POST"])
def receive_data():
    data = request.json
    print("Data received:", data)
    return jsonify({"status": "ok"}), 200

if __name__ == "__main__":
    app.run(port=5000)
