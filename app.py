from flask import Flask, render_template, request
import pandas as pd
import pickle
import numpy as np

app = Flask(__name__)

with open('model.pkl', 'rb') as f:
    model = pickle.load(f)

with open('encoders.pkl', 'rb') as f:
    encoders = pickle.load(f)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    if request.method == 'POST':
        gender = request.form['gender']
        age = float(request.form['age'])
        hypertension = int(request.form['hypertension'])
        heart_disease = int(request.form['heart_disease'])
        smoking_history = request.form['smoking_history']
        bmi = float(request.form['bmi'])
        hba1c_level = float(request.form['HbA1c_level'])
        blood_glucose_level = float(request.form['blood_glucose_level'])

        input_data = pd.DataFrame({
            'gender': [gender],
            'age': [age],
            'hypertension': [hypertension],
            'heart_disease': [heart_disease],
            'smoking_history': [smoking_history],
            'bmi': [bmi],
            'HbA1c_level': [hba1c_level],
            'blood_glucose_level': [blood_glucose_level]
        })

        input_data['gender'] = encoders['le_gender'].transform(input_data['gender'])
        input_data['smoking_history'] = encoders['le_smoking'].transform(input_data['smoking_history'])
        
        input_data[encoders['numerical_features']] = encoders['scaler'].transform(
            input_data[encoders['numerical_features']]
        )

        prediction = model.predict(input_data[encoders['feature_columns']])[0]

        return render_template('result.html', prediction=prediction)

if __name__ == '__main__':
    app.run(debug=False, port=5001)