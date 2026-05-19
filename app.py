from flask import Flask, render_template, request
from ai_model import correct_text

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():

    original_text = ""
    corrected_text = ""
    error = ""

    if request.method == "POST":

        original_text = request.form.get("text", "").strip()

        if original_text:

            try:
                corrected_text = correct_text(original_text)

            except Exception as e:
                error = str(e)

        else:
            error = "Please enter some text."

    return render_template(
        "index.html",
        original_text=original_text,
        corrected_text=corrected_text,
        error=error
    )

if __name__ == "__main__":
    app.run(debug=False)