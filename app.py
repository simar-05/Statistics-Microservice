from flask import Flask, request, jsonify
import math

app = Flask(__name__)


@app.route("/statistics", methods=["POST"])
def calculate_statistics():
    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({"error": "Invalid JSON request"}), 400

    numbers = data.get("numbers")

    if not isinstance(numbers, list):
        return jsonify({"error": "Numbers must be a list"}), 400

    if not numbers:
        return jsonify({"error": "List of numbers is empty"}), 400

    if not all(
        type(n) in (int, float) and math.isfinite(n)
        for n in numbers
    ):
        return jsonify({"error": "List must contain valid numbers"}), 400

    total = sum(numbers)
    average = total / len(numbers)

    return jsonify({
        "total": total,
        "average": average
    })


@app.route("/completion", methods=["POST"])
def calculate_completion():
    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({"error": "Invalid JSON request"}), 400

    completed = data.get("completed")
    total = data.get("total")

    if type(completed) is not int or type(total) is not int:
        return jsonify({
            "error": "Completed and total must be integers"
        }), 400

    if completed < 0 or total < 0 or completed > total:
        return jsonify({
            "error": "Invalid completed or total count"
        }), 400

    if total == 0:
        percentage = 0
    else:
        percentage = (completed / total) * 100

    return jsonify({
        "completion_percentage": percentage
    })


if __name__ == "__main__":
    app.run(port=5002)
    