from flask import Flask, render_template, request, jsonify
from agent import FileOrganizerAgent

app = Flask(__name__)
agent = FileOrganizerAgent()

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/organize", methods=["POST"])
def organize():
    folder_path = request.form.get("folder_path")
    result = agent.run({"folder_path": folder_path})
    return jsonify(result)

if __name__ == "__main__":
    app.run(debug=True)
