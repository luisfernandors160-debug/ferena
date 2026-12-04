
from flask import Flask, send_from_directory
import os

app = Flask(__name__)

# Directorio principal del proyecto
CARPETA = os.path.dirname(os.path.abspath(__file__))

# Página principal
@app.route("/")
def inicio():
    return send_from_directory(CARPETA, "index.html")

# Archivos CSS, JS e imágenes
@app.route("/<path:archivo>")
def archivos(archivo):
    return send_from_directory(CARPETA, archivo)


if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=9090,
        debug=False
    )
