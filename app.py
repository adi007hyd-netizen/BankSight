from flask import Flask, request, jsonify
from flask_cors import CORS
import pandas as pd
import pickle
app = Flask(__name__)
CORS(app)
# Load trained BankSight model
with open("BankSight_RandomForest.pkl", "rb") as file:
    artifact = pickle.load(file)
model = artifact["pipeline"]
features = artifact["feature_columns"]
@app.route("/")
def home():
    return "Welcome to BankSight ML API!"
@app.route("/predict", methods=["POST"])
def predict():
    try:
        data = request.get_json()
        customer = pd.DataFrame([data])
        # Ensure correct feature order
        customer = customer[features]
        prediction = model.predict(customer)[0]
        probabilities = model.predict_proba(customer)[0]
        result = "Yes" if prediction == 1 else "No"
        return jsonify({
            "subscription_prediction": result,
            "no_probability": round(float(probabilities[0]) * 100, 2),
            "yes_probability": round(float(probabilities[1]) * 100, 2)
        })
    except Exception as e:
        return jsonify({"error": str(e)}), 400
if __name__ == "__main__":
    app.run(debug=True, port=5000)