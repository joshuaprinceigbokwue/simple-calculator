from flask import Flask, request, jsonify
from flask_cors import CORS
from calculator import calculate

app = Flask(__name__)
CORS(app)

@app.route("/calculate", methods=["POST"])
def calculator():

    data = request.get_json()

    num1 = float(data["num1"])
    num2 = float(data["num2"])
    operation = data["operation"]

    result = calculate(num1, num2, operation)

    return jsonify({
        "result": result
    })

if __name__ == "__main__":
    app.run(debug=True)