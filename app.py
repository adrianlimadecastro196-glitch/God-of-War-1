import os
from flask import Flask, send_from_directory

app = Flask(__name__, static_folder='.')

@app.route('/')
def index():
    # Entrega a jornada das 60 fases do Kratos em 3D na rota principal
    return send_from_directory('.', 'index.html')

if __name__ == '__main__':
    porta = int(os.environ.get("PORT", 10000))
    app.run(host='0.0.0.0', port=porta)
