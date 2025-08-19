from flask import Flask, render_template, request
import pickle
import numpy as np
import pandas as pd
import os

# Initialize Flask app
app = Flask(__name__)

# Load the best fraud detection model (update path if needed)
model_path = os.path.join('..', 'src', 'models', 'best_model_fraud_detection.pkl')
with open(model_path, 'rb') as f:
    fraud_model = pickle.load(f)

@app.route('/', methods=['GET', 'POST'])
def predict_fraud():
    prediction = None

    if request.method == 'POST':
        try:
            # Collect input values from form
            transaction_amount = float(request.form['transaction_amount'])
            transaction_type = request.form['transaction_type']  # e.g., 'debit', 'credit'
            customer_age = int(request.form['customer_age'])
            device_type = request.form['device_type']  # e.g., 'mobile', 'web'
            time_of_day = int(request.form['time_of_day'])  # e.g., 0-23 hour

            # Encode categorical features if needed (ensure this matches preprocessing in pipeline)
            input_data = pd.DataFrame([{
                'TransactionAmount': transaction_amount,
                'TransactionType': transaction_type,
                'CustomerAge': customer_age,
                'DeviceType': device_type,
                'TimeOfDay': time_of_day
            }])

            # Make prediction
            prediction_result = fraud_model.predict(input_data)[0]
            prediction = "Fraudulent ❌" if prediction_result == 1 else "Legitimate ✅"

        except Exception as e:
            prediction = f"Error: {str(e)}"

    return render_template('index.html', prediction=prediction)

if __name__ == '__main__':
    app.run(debug=True)
