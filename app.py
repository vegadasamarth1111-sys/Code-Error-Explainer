from flask import Flask, render_template, request
import json

app = Flask(__name__)

# load error database
with open("errors.json") as f:
    errors = json.load(f)

@app.route("/", methods=["GET","POST"])
def home():
    explanation = ""

    if request.method == "POST":
        language = request.form.get("language")
        error_name = request.form.get("error", "").strip()

        # Extract simple name for Java or other languages
        simple_error_name = error_name.split('.')[-1]

        if language in errors:
            lang_db = errors[language]
            if simple_error_name in lang_db:
                explanation = lang_db[simple_error_name]
            elif error_name in lang_db:
                explanation = lang_db[error_name]
            else:
                explanation = f"Error not found in {language} database."
        else:
            explanation = "Please select a valid language."

    return render_template("index.html", explanation=explanation)

if __name__ == "__main__":
    app.run(debug=True)