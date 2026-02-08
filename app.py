from flask import Flask, render_template, request, jsonify, redirect, url_for, flash
import os
from datetime import datetime
from chatbot import chatbot_response   # <-- IMPORT GEMINI RESPONSE

app = Flask(__name__)

# -------------------------
# Load ML model
# -------------------------
pm = None
try:
    from model.pregnancy_model import PregnancyModel
    pm = PregnancyModel(model_path=os.path.join("model", "saved_model", "pregnancy_model.joblib"))
    print("Model loaded successfully.")
except Exception as e:
    print("Model not loaded:", e)


# -------------------------
# Webpages
# -------------------------
@app.route("/")
def index():
    return render_template("index.html")

@app.route("/dashboard")
def dashboard():
    return render_template("dashboard.html")

@app.route("/nutrition")
def nutrition():
    return render_template("nutrition.html")

@app.route("/exercise")
def exercise():
    return render_template("exercise.html")

@app.route("/resources")
def resources():
    return render_template("resources.html")

@app.route("/tracker")
def tracker():
    return render_template("tracker.html")


# -------------------------
# ML Predictor
# -------------------------
@app.route("/ml_predictor", methods=["GET", "POST"])
def ml_predictor():
    if request.method == "POST":
        if pm is None:
            flash("Model not found. Train it first.", "danger")
            return redirect(url_for("ml_predictor"))

        try:
            data = {
                "Age": request.form["Age"],
                "SystolicBP": request.form["SystolicBP"],
                "DiastolicBP": request.form["DiastolicBP"],
                "BS": request.form["BS"],
                "BodyTemp": request.form["BodyTemp"],
                "HeartRate": request.form["HeartRate"],
            }

            pred_prob, pred_label, pred_class = pm.predict(data)
            probs = pm.predict_probs(data) if hasattr(pm, "predict_probs") else None

            return render_template(
                "ml_predictor.html",
                result={
                    "risk_probability": round(pred_prob, 3),
                    "risk_label": pred_label,
                    "risk_class": pred_class,
                    "probs": probs,
                },
                form=data
            )

        except Exception as e:
            flash(str(e), "danger")
            return render_template("ml_predictor.html")

    return render_template("ml_predictor.html")


# -------------------------
# API Prediction
# -------------------------
@app.route("/api/predict", methods=["POST"])
def api_predict():
    if pm is None:
        return jsonify({"error": "Model missing"}), 500

    req = request.get_json()
    try:
        pred_prob, pred_label, pred_class = pm.predict(req)
        return jsonify({
            "risk_probability": pred_prob,
            "risk_label": pred_label,
            "risk_class": pred_class
        })
    except Exception as e:
        return jsonify({"error": str(e)}), 500


# -------------------------
# CHATBOT PAGE
# -------------------------
@app.route("/chatbot")
def chatbot():
    return render_template("chatbot.html")


# -------------------------
# CHATBOT API — GEMINI
# -------------------------
@app.route("/chatbot_api", methods=["POST"])
def chatbot_api():
    user_message = request.json.get("message", "")

    reply = chatbot_response(user_message)   # <-- USE GEMINI

    return jsonify({"reply": reply})


# -------------------------
# Run App
# -------------------------
if __name__ == "__main__":
    app.run(debug=True)
