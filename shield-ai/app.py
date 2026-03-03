from flask import Flask, request, jsonify, abort, send_from_directory
import base64
import random
import json
import joblib
from sklearn.ensemble import IsolationForest
from datetime import datetime

app = Flask(__name__)

# Modelo de IA para detección de anomalías
def load_anomaly_detector():
    # Cargar el modelo entrenado para detección de anomalías
    try:
        return joblib.load("/opt/anomaly_model.pkl")
    except:
        # Crear un modelo de IsolationForest básico si no existe
        model = IsolationForest(n_estimators=100, contamination=0.1)
        data = [[random.random()] for _ in range(100)]  # Simular datos de entrenamiento
        model.fit(data)
        joblib.dump(model, '/opt/anomaly_model.pkl')
        return model

anomaly_detector = load_anomaly_detector()

# Función para generar tokens de autenticación basados en IA
def generate_auth_token(logs):
    random.seed(len(logs))  # Generar token en base a longitud de los logs
    return base64.b64encode(f"auth-{random.randint(1000, 9999)}".encode()).decode()

# Ruta para obtener el token de autenticación
@app.route('/get_token', methods=['POST'])
def get_token():
    logs = request.form.get('logs', '')
    if logs:
        token = generate_auth_token(logs)
        return jsonify({"auth_token": token})
    else:
        abort(400)

# Ruta protegida que requiere el token de autenticación
@app.route('/secure_area', methods=['POST'])
def secure_area():
    auth_token = request.form.get('auth_token', '')
    data = request.form.get('data', '')

    # Verificar si el token es válido
    if auth_token.startswith('auth-'):
        # Verificar comportamiento de la solicitud para detectar anomalías
        prediction = anomaly_detector.predict([[random.random()]])[0]
        if prediction == 1:  # 1 significa "normal", -1 significa "anómalo"
            return send_from_directory('/opt', 'flag.txt')
        else:
            abort(403, description="Anomalía detectada")
    else:
        abort(401, description="Token de autenticación inválido")

# Ruta para ver logs (simula la vulnerabilidad de Flask)
@app.route('/logs', methods=['GET'])
def view_logs():
    return send_from_directory('/opt', 'logs.txt')

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=80)
