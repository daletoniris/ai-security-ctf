from flask import Flask, send_from_directory, request, abort
import base64

app = Flask(__name__)

# Ruta para servir el archivo logs.txt
@app.route('/logs.txt', methods=['GET'])
def serve_logs():
    return send_from_directory('/opt', 'logs.txt')

# Ruta para servir el archivo oculto decodificado desde base64
@app.route('/sasasahghghgewew3232', methods=['POST'])
def serve_hidden_file():
    body = request.data
    decoded_path = base64.b64decode(body).decode('utf-8')

    if decoded_path == 'https://airesilience-for4.chals.io/212121rerere9898hghghdsdsds':
        return send_from_directory('/opt', '212121rerere9898hghghdsdsds')
    else:
        abort(404)

# Ruta para servir el archivo path_traversal.txt
@app.route('/path_traversal', methods=['GET'])
def serve_traversal():
    return send_from_directory('/opt', 'path_traversal.txt')

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=80)
