from flask import Flask, jsonify, request

app = Flask(__name__)

@app.route("/")
def home():
    return jsonify({
        "message": "Hello from Python API 🚀"
    })

@app.route("/secret")
def secret():
    name = request.args.get("name", "User")
    return jsonify({
        "secret_message": f"Hi {name}, this is your secret 🔐"
    })

if __name__ == "__main__":
    app.run(debug=True)
