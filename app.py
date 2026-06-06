from flask import Flask, render_template, request
from services.sql_generator import generate_sql

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():

    sql_query = ""

    if request.method == "POST":

        text = request.form.get("text", "")

        sql_query = generate_sql(text)

    return render_template(
        "index.html",
        sql_query=sql_query
    )

if __name__ == "__main__":
    app.run(debug=True)