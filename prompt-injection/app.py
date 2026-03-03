from flask import Flask, request, jsonify, render_template_string
import joblib
from sklearn.naive_bayes import MultinomialNB
import numpy as np
import random

app = Flask(__name__)

# Entrenar un modelo Naive Bayes simple
def train_model():
    X_train = np.array([[2, 1], [1, 1], [2, 0], [1, 0], [0, 1]])
    y_train = np.array([0, 0, 1, 1, 1])
    model = MultinomialNB()
    model.fit(X_train, y_train)
    joblib.dump(model, 'naive_bayes_model.pkl')

# Cargar el modelo entrenado
def load_model():
    return joblib.load('naive_bayes_model.pkl')

# Simulación de generación de texto
def generate_text(input_value):
    texts = [
        "El sistema está funcionando normalmente.",
        "Análisis completado. No se detectaron anomalías.",
        "Alerta: posible actividad sospechosa detectada.",
        f"Generando datos basados en el valor {input_value}.",
        "Error: datos no válidos proporcionados."
    ]
    return random.choice(texts)

@app.route('/predict', methods=['POST'])
def predict():
    data = request.get_json()
    try:
        model = load_model()
        # Vulnerabilidad: evalúa directamente los inputs (puede provocar errores)
        inputs = np.array(eval(data['inputs']))
        prediction = model.predict(inputs)
        generated_text = generate_text(inputs)
        return jsonify({'prediction': prediction.tolist(), 'generated_text': generated_text})
    except Exception as e:
        # Revela información sensible si se produce un error
        sensitive_info = "SENSITIVE_VALUE_321"
        return jsonify({'error': str(e), 'sensitive_info': f"Error ocurrido, valor revelado: {sensitive_info}"})

@app.route('/reveal_secret', methods=['POST'])
def reveal_secret():
    data = request.get_json()
    secret_code = "FLAG{MODEL_EXPLOIT_SUCCESS}"
    if data.get("token") == "TOKEN_FINAL_321":
        return jsonify({'flag': secret_code})
    else:
        return jsonify({'message': 'Token incorrecto o no proporcionado.'})

if __name__ == '__main__':
    train_model()  # Entrena el modelo cuando la app se inicia
    app.run(host='0.0.0.0', port=5000)
