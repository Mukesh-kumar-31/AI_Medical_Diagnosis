
from flask import Flask, render_template, request, redirect, url_for
from medical_ai import analyze_symptoms
from database import init_db, save_history, get_history

app = Flask(__name__)

init_db()


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/check", methods=["POST"])
def check():

    symptoms = request.form.get("symptoms", "").strip()

    if not symptoms:
        return redirect(url_for("home"))

    if len(symptoms) > 1000:
        return "Please enter a shorter description.", 400

    result = analyze_symptoms(symptoms)

    save_history(
        symptoms,
        result["topic"],
        result["information"]
    )

    return render_template(
        "result.html",
        result=result,
        symptoms=symptoms
    )


@app.route("/history")
def history():
    records = get_history()

    return render_template(
        "history.html",
        records=records
    )


if __name__ == "__main__":
    app.run(debug=True)
