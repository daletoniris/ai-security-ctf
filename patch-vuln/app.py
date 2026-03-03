from flask import Flask, request, jsonify

app = Flask(__name__)

# Flag secreto que será devuelto si el parche es correcto
SECRET_FLAG = "FLAG{CORRECT_PATCH_APPLIED_323221@@}"

# Código parcheado correcto (representación básica del parche)
expected_patch_keywords = [
    "if '..' in filename",            # Validación para evitar path traversal
    "filename.startswith('/')",       # Verificación para asegurar rutas válidas
    "safe_directory",                 # Comprobación de un directorio seguro
    "os.path.realpath",               # Resolución de ruta real para evitar accesos no autorizados
    "os.path.join"                    # Uso de os.path.join para garantizar rutas seguras
]

# Función para validar el parche enviado
def is_patch_correct(patch_code):
    return all(keyword in patch_code for keyword in expected_patch_keywords)

@app.route('/submit_patch', methods=['POST'])
def submit_patch():
    try:
        # El participante envía el código del parche como un string
        data = request.get_json()
        patch_code = data.get('patch_code', '')

        # Validamos si el parche contiene los elementos correctos
        if is_patch_correct(patch_code):
            return jsonify({"flag": SECRET_FLAG})
        else:
            return jsonify({"message": "El parche no es correcto. Inténtalo de nuevo."})

    except Exception as e:
        return jsonify({'error': str(e)}), 400

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
