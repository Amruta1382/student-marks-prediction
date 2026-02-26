from flask import Flask, render_template, request
import pickle
import os

app = Flask(__name__)

# =========================
# Load Model (Deploy Safe)
# =========================
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
model_path = os.path.join(BASE_DIR, "model.pkl")

model = pickle.load(open(model_path, "rb"))

# =========================
# Home Page
# =========================
@app.route('/')
def home():
    return render_template("index.html")

# =========================
# Prediction Route
# =========================
@app.route('/predict', methods=['POST'])
def predict():
    try:
        hours = float(request.form['hours'])

        if hours < 0:
            prediction_text = "Study hours must be 0 or a positive number."
        else:
            marks = model.predict([[hours]])[0]
            marks = max(0, min(100, marks))  # limit between 0–100
            prediction_text = f"Predicted Marks: {marks:.2f}%"

    except:
        prediction_text = "Please enter a valid number."

    return render_template("index.html", prediction_text=prediction_text)

# =========================
# Run App
# =========================
if __name__ == "__main__":
    app.run(debug=True)