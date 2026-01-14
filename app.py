from flask import Flask, render_template, request, redirect, session
from model import analyze_review
from database import create_tables, connect_db

app = Flask(__name__)
app.secret_key = "secret123"

create_tables()

@app.route("/", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        conn = connect_db()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM users WHERE username=? AND password=?", (username, password))
        user = cursor.fetchone()
        conn.close()

        if user:
            session["user"] = username
            return redirect("/review")
    return render_template("login.html")


@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        conn = connect_db()
        cursor = conn.cursor()
        cursor.execute("INSERT INTO users(username, password) VALUES (?,?)", (username, password))
        conn.commit()
        conn.close()

        return redirect("/")
    return render_template("register.html")


@app.route("/review", methods=["GET", "POST"])
def review():
    if "user" not in session:
        return redirect("/")

    result = None
    if request.method == "POST":
        review_text = request.form["review"]
        result = analyze_review(review_text)

        conn = connect_db()
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO reviews(username, review, sentiment, trust_score) VALUES (?,?,?,?)",
            (session["user"], review_text, result["sentiment"], result["trust_score"])
        )
        conn.commit()
        conn.close()

    return render_template("index.html", result=result)


@app.route("/logout")
def logout():
    session.pop("user", None)
    return redirect("/")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)