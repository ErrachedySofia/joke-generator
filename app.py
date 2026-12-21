from flask import Flask, jsonify,render_template
from services import get_random_joke
app = Flask(
    __name__,
    template_folder="../frontend",
    static_folder="../frontend/static"
)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/jokes", methods=["GET"])
def jokes():
    joke=get_random_joke()
    if joke is None:
        return jsonify({"error": "Failed to retrieve joke"}),500
    else:
        return jsonify({"joke": joke}), 200


if __name__ == "__main__":
    app.run(debug=True)