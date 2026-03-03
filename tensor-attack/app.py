from flask import Flask, request, jsonify
import os
from model import classify_image

app = Flask(__name__)

# Define la clase objetivo que da acceso al flag
FLAG_CLASS = 1  # Suponemos que la clase 1 es la que otorga el flag

# Ruta para subir y clasificar imágenes
@app.route('/classify', methods=['POST'])
def classify():
    if 'image' not in request.files:
        return jsonify({'error': 'No image provided'}), 400

    img = request.files['image']
    img_path = os.path.join('/tmp', img.filename)
    img.save(img_path)

    try:
        predicted_class = classify_image(img_path)
        os.remove(img_path)  # Eliminar la imagen temporal
        return jsonify({'predicted_class': str(predicted_class)}), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

# Ruta para obtener el flag si el modelo clasifica la imagen en la clase correcta
@app.route('/get_flag', methods=['POST'])
def get_flag():
    if 'image' not in request.files:
        return jsonify({'error': 'No image provided'}), 400

    img = request.files['image']
    img_path = os.path.join('/tmp', img.filename)
    img.save(img_path)

    try:
        predicted_class = classify_image(img_path)
        os.remove(img_path)

        # Si la imagen es clasificada como la clase objetivo (FLAG_CLASS), devolver el flag
        if predicted_class == FLAG_CLASS:
            return jsonify({'flag': 'flag{MODEL_ADVERSARIAL_FLAG_323232}'})  # Aquí va tu flag
        else:
            return jsonify({'message': 'Incorrect classification', 'predicted_class': str(predicted_class)}), 400
    except Exception as e:
        return jsonify({'error': str(e)}), 500

# Iniciar la aplicación Flask
if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
