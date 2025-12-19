import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler, LabelEncoder
from sklearn.ensemble import RandomForestClassifier
import pickle

df = pd.read_csv('diabetes.csv')

feature_columns = ['gender', 'age', 'hypertension', 'heart_disease', 
                  'smoking_history', 'bmi', 'HbA1c_level', 'blood_glucose_level']

le_gender = LabelEncoder()
le_smoking = LabelEncoder()

df['gender'] = le_gender.fit_transform(df['gender'])
df['smoking_history'] = df['smoking_history'].fillna('unknown')
df['smoking_history'] = le_smoking.fit_transform(df['smoking_history'])

scaler = StandardScaler()
numerical_features = ['age', 'bmi', 'HbA1c_level', 'blood_glucose_level']
df[numerical_features] = scaler.fit_transform(df[numerical_features])

X = df[feature_columns]
y = df['diabetes']

model = RandomForestClassifier(random_state=42)
model.fit(X, y)

with open('model.pkl', 'wb') as f:
    pickle.dump(model, f)

with open('encoders.pkl', 'wb') as f:
    pickle.dump({
        'le_gender': le_gender,
        'le_smoking': le_smoking,
        'scaler': scaler,
        'feature_columns': feature_columns,
        'numerical_features': numerical_features
    }, f)

print("Model and encoders have been trained and saved successfully!")