from flask import Flask, jsonify, request, render_template

app = Flask(__name__)

@app.route("/")
def home():
    return "Flask To-Do App Running íº€"

@app.route("/api", methods=["GET"])
def api_data():
    return jsonify({
        "status": "success",
        "message": "Initial API response"
    })

if __name__ == "__main__":
    app.run(debug=True)

