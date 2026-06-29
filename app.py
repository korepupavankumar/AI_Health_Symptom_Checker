from flask import Flask, render_template, request, redirect
import sqlite3
import pickle
import pandas as pd

app = Flask(__name__)

# Load model
model = pickle.load(open("model.pkl", "rb"))

# Load dataset
dataset = pd.read_csv("Training.csv")

# Remove prognosis column
symptom_columns = dataset.columns[:-1]


# -------------------------
# Create Database
# -------------------------
def create_table():
    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            email TEXT,
            password TEXT
        )
    """)

    conn.commit()
    conn.close()


create_table()


# -------------------------
# Login Page
# -------------------------
@app.route("/")
def home():
    return render_template("login.html")


# -------------------------
# Login Validation
# -------------------------
@app.route("/login", methods=["POST"])
def login():

    email = request.form["email"]
    password = request.form["password"]

    conn = sqlite3.connect("users.db")
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM users WHERE email=? AND password=?",
        (email, password)
    )

    user = cursor.fetchone()

    conn.close()

    if user:
        return redirect("/dashboard")

    return "Invalid Login"


# -------------------------
# Register
# -------------------------
@app.route("/register", methods=["GET", "POST"])
def register():

    if request.method == "POST":

        name = request.form["name"]
        email = request.form["email"]
        password = request.form["password"]

        conn = sqlite3.connect("users.db")
        cursor = conn.cursor()

        cursor.execute(
            "INSERT INTO users(name,email,password) VALUES(?,?,?)",
            (name, email, password)
        )

        conn.commit()
        conn.close()

        return redirect("/")

    return render_template("register.html")


# -------------------------
# Dashboard
# -------------------------
@app.route("/dashboard")
def dashboard():
    return render_template("dashboard.html")


# -------------------------
# Prediction Page
# -------------------------
@app.route("/predict")
def predict_page():

    symptoms = sorted(symptom_columns)

    return render_template(
        "predict.html",
        symptoms=symptoms
    )


# -------------------------
# Prediction
# -------------------------
@app.route("/predict", methods=["POST"])
def predict():

    symptoms_text = request.form["symptoms"]

    symptom_list = symptoms_text.split(",")

    input_data = [0] * len(symptom_columns)

    for symptom in symptom_list:

        symptom = symptom.strip().lower()

        if symptom in symptom_columns:
            index = symptom_columns.get_loc(symptom)
            input_data[index] = 1

    prediction = model.predict([input_data])

    disease = prediction[0]

    return render_template(
        "result.html",
        disease=disease
    )


# -------------------------
# Chatbot
# -------------------------
@app.route("/chatbot")
def chatbot():
    return render_template("chatbot.html")


if __name__ == "__main__":
    app.run(debug=True)