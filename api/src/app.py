from flask import Flask, jsonify
import os

app = Flask(__name__)

# Catálogo local de documentos simulados
documentos = [
    {
        "id": 1,
        "nombre": "Manual de usuario",
        "categoria": "Manuales",
        "estado": "Disponible"
    },
    {
        "id": 2,
        "nombre": "Guía de instalación",
        "categoria": "Guías",
        "estado": "Disponible"
    },
    {
        "id": 3,
        "nombre": "Política de seguridad",
        "categoria": "Normativas",
        "estado": "En revisión"
    }
]


@app.route("/health", methods=["GET"])
def health():
    return jsonify({
        "status": "healthy",
        "service": "api"
    }), 200


@app.route("/api/documentos", methods=["GET"])
def obtener_documentos():
    return jsonify({
        "total": len(documentos),
        "documentos": documentos
    }), 200


if __name__ == "__main__":
    puerto = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=puerto)
