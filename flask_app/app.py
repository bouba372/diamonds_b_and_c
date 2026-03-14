import inspect
import os

import requests
from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

API_HOST = os.environ.get("API_HOST", "http://api:8888").rstrip("/")

CUT_OPTIONS = ["Fair", "Good", "Very Good", "Premium", "Ideal"]
COLOR_OPTIONS = ["D", "E", "F", "G", "H", "I", "J"]
CLARITY_OPTIONS = ["I1", "SI2", "SI1", "VS2", "VS1", "VVS2", "VVS1", "IF"]


@app.route("/", methods=["GET"])
def index():
    return render_template(
        "index.html",
        cut_options=CUT_OPTIONS,
        color_options=COLOR_OPTIONS,
        clarity_options=CLARITY_OPTIONS,
        prediction=None,
        form_values=None,
    )


@app.route("/predict", methods=["POST"])
def predict():
    form_values = {
        "carat": float(request.form.get("carat", 1.0)),
        "cut": request.form.get("cut", "Ideal"),
        "color": request.form.get("color", "E"),
        "clarity": request.form.get("clarity", "SI2"),
        "depth": float(request.form.get("depth", 61.0)),
        "table": float(request.form.get("table", 57.0)),
        "x": float(request.form.get("x", 5.5)),
        "y": float(request.form.get("y", 5.5)),
        "z": float(request.form.get("z", 3.5)),
    }
    url = f"{API_HOST}/predict_one"
    prediction = None
    error = None
    try:
        resp = requests.post(url, json=form_values, timeout=15)
        resp.raise_for_status()
        data = resp.json()
        prediction = data.get("price")
        inspect(data)  # Affiche la réponse complète pour le debug
        if prediction is None:
            error = "Réponse API invalide (pas de 'price')."
    except requests.RequestException as e:
        error = f"API indisponible: {e}"
        print(f"Erreur API: {e}")
    except (ValueError, KeyError) as e:
        error = f"Erreur réponse: {e}"
        print(f"Erreur réponse: {e}")

    return render_template(
        "index.html",
        cut_options=CUT_OPTIONS,
        color_options=COLOR_OPTIONS,
        clarity_options=CLARITY_OPTIONS,
        prediction=prediction,
        form_values=form_values,
        error=error,
    )


@app.route("/api/predict", methods=["POST"])
def api_predict():
    """JSON endpoint for programmatic calls."""
    payload = request.get_json() or {}
    url = f"{API_HOST}/predict_one"
    try:
        resp = requests.post(url, json=payload, timeout=15)
        resp.raise_for_status()
        return jsonify(resp.json())
    except requests.RequestException as e:
        return jsonify({"error": str(e)}), 502

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)