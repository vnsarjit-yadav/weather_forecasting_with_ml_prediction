from flask import Flask, request, jsonify
import pandas as pd
import os
from sklearn.tree import DecisionTreeClassifier
from sklearn.preprocessing import LabelEncoder
from flask_cors import CORS   # ✅ IMPORTANT

app = Flask(__name__)
CORS(app)  # ✅ allow frontend requests

FILE = "weather_data.csv"

# Create CSV if not exists
if not os.path.exists(FILE):
    df = pd.DataFrame(columns=["temp", "humidity", "condition", "label"])
    df.to_csv(FILE, index=False)

# ================= SAVE DATA =================
@app.route("/save", methods=["POST"])
def save_data():
    try:
        data = request.json

        df = pd.read_csv(FILE)

        new_row = {
            "temp": data["temp"],
            "humidity": data["humidity"],
            "condition": data["condition"],
            "label": data["label"]
        }

        df = pd.concat([df, pd.DataFrame([new_row])], ignore_index=True)
        df.to_csv(FILE, index=False)

        return jsonify({"message": "Data saved successfully"})
    except Exception as e:
        return jsonify({"error": str(e)}), 500


# ================= PREDICT =================
@app.route("/predict", methods=["POST"])
def predict():
    try:
        data = request.json

        df = pd.read_csv(FILE)

        if len(df) < 5:
            return jsonify({"prediction": "Not enough data"})

        le_condition = LabelEncoder()
        df["condition"] = le_condition.fit_transform(df["condition"])

        le_label = LabelEncoder()
        df["label"] = le_label.fit_transform(df["label"])

        X = df[["temp", "humidity", "condition"]]
        y = df["label"]

        model = DecisionTreeClassifier()
        model.fit(X, y)

        try:
            input_condition = le_condition.transform([data["condition"]])[0]
        except:
            input_condition = 0

        prediction = model.predict([[data["temp"], data["humidity"], input_condition]])
        result = le_label.inverse_transform(prediction)[0]

        return jsonify({"prediction": result})

    except Exception as e:
        return jsonify({"error": str(e)}), 500


if __name__ == "__main__":
    app.run(debug=True)