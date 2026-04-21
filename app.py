from flask import Flask, render_template, request
from summarizer import summarize_text

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    result = None

    if request.method == "POST":
        text = request.form.get("text")

        # File upload support
        if "file" in request.files and request.files["file"].filename != "":
            file = request.files["file"]
            text = file.read().decode("utf-8")

        if text:
            result = summarize_text(text, 2)

    return render_template("index.html", result=result)


if __name__ == "__main__":
    app.run(debug=True)