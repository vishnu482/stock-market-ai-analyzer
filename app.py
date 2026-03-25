from flask import Flask, render_template, request
import os
from model import analyze_chart

app = Flask(__name__)

UPLOAD_FOLDER = "uploads"
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/predict", methods=["POST"])
def predict():

    file = request.files["image"]

    path = os.path.join(app.config["UPLOAD_FOLDER"], file.filename)

    file.save(path)

    result = analyze_chart(path)

    return render_template("index.html", prediction=result)


if __name__ == "__main__":
    app.run(debug=True)