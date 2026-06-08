import json
import requests

input_data_for_model = {
    'Pregnancies': 6,
    'Glucose': 148,
    'BloodPressure': 72,
    'SkinThickness': 35,
    'Insulin': 0,
    'BMI': 33.6,
    'DiabetesPedigreeFunction': 0.627,
    'Age': 50
}

response = requests.post(
    "http://127.0.0.1:8000/diabetes_prediction",
    json=input_data_for_model
)

print(response.text)