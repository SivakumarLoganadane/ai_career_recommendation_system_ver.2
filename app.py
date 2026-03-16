from flask import Flask, render_template, request, redirect
import sqlite3

from services.recommendation_service import recommend_careers
from services.college_service import recommend_colleges
from utils.sentiment import analyze_sentiment

import os

app = Flask(__name__)


@app.route('/')
def login_page():
    return render_template("login.html")


@app.route('/signup')
def signup_page():
    return render_template("signup.html")

@app.route('/signup', methods=['POST'])
def signup():

    username = request.form["username"]
    password = request.form["password"]

    conn = sqlite3.connect("database.db")

    conn.execute(
        "INSERT INTO users (username, password) VALUES (?, ?)",
        (username, password)
    )

    conn.commit()
    conn.close()

    return redirect("/")


@app.route('/login', methods=['POST'])
def login():

    username = request.form["username"]
    password = request.form["password"]

    conn = sqlite3.connect("database.db")

    user = conn.execute(
        "SELECT * FROM users WHERE username=? AND password=?",
        (username, password)
    ).fetchone()

    if user:
        return redirect("/dashboard")

    return "Invalid Login"


@app.route('/dashboard')
def dashboard():
    return render_template("dashboard.html")


@app.route('/recommend', methods=['POST'])
def recommend():

    data = request.form

    ai = int(data.get("ai", 0) or 0)
    business = int(data.get("business", 0) or 0)
    design = int(data.get("design", 0) or 0)
    math = int(data.get("math", 0) or 0)

    text = data.get("interest", "")

    sentiment = analyze_sentiment(text)

    user_vector = [ai, business, design, math]

    # ⭐ THIS LINE WAS MISSING
    careers = recommend_careers(user_vector)

    career_name = careers[0]["career"]

    print("Predicted Career:", career_name)

    colleges = recommend_colleges(career_name)

    print("Colleges Found:", colleges)

    return render_template(
        "result.html",
        careers=careers,
        colleges=colleges,
        sentiment=sentiment
    )
    


if __name__ == "__main__":
    app.run(debug=True)