from flask import Flask, render_template, request
from summarizer import summarize_text

app = Flask(__name__)

print("APP STARTED")

@app.route("/", methods=["GET", "POST"])
def home():
    print("HOME ROUTE HIT")   # 👈 always prints on page load

    result = None

    if request.method == "POST":
        print("POST REQUEST RECEIVED")   # 👈 must print on button click

        text = request.form["text"]
        length = int(request.form["length"])

        result = summarize_text(text, length)

        print("DEBUG OUTPUT:", result)

    return render_template("index.html", result=result)

if __name__ == "__main__":
    app.run(debug=True, use_reloader=False)