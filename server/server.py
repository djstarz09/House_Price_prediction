from flask import Flask, request, jsonify
from flask_cors import CORS
from . import util

app = Flask(__name__)
# GitHub Pages is a static public frontend; the API accepts requests from browsers.
# Restrict this to your GitHub Pages origin after deployment if desired.
CORS(app, resources={r"/*": {"origins": "*"}})

@app.get("/")
def health():
    return jsonify({"status": "ok", "service": "Bangalore House Price Prediction API"})

@app.get("/get_location_names")
def get_location_names():
    try:
        return jsonify({"locations": util.get_location_names()})
    except Exception:
        app.logger.exception("Unable to load locations")
        return jsonify({"error": "Model artifacts could not be loaded."}), 500

@app.post("/predict_home_price")
def predict_home_price():
    try:
        data = request.get_json(silent=True) or request.form
        required = ("total_sqft", "location", "bhk", "bath")
        missing = [key for key in required if key not in data]
        if missing:
            return jsonify({"error": "Missing fields: " + ", ".join(missing)}), 400
        sqft = float(data["total_sqft"])
        bhk = int(data["bhk"])
        bath = int(data["bath"])
        location = str(data["location"])
        if sqft <= 0 or bhk < 1 or bath < 1:
            return jsonify({"error": "Area, BHK and bathrooms must be positive values."}), 400
        price = util.get_estimated_price(location, sqft, bhk, bath)
        return jsonify({"estimated_price": price})
    except (TypeError, ValueError) as exc:
        return jsonify({"error": str(exc) or "Invalid input."}), 400
    except Exception:
        app.logger.exception("Prediction failed")
        return jsonify({"error": "Prediction failed. Check the backend logs."}), 500

# Load at process startup so configuration/model errors appear in deployment logs.
util.load_saved_artifacts()
