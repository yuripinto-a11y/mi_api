from flask import Flask, request, jsonify
from flask_cors import CORS
import sqlite3
import os

app = Flask(__name__)
CORS(app)  # Permite acceso desde GitHub Pages

DB_NAME = "datos.db"

# -------------------------
# Inicialización de la base
# -------------------------
def init_db():
    if not os.path.exists(DB_NAME):
        conn = sqlite3.connect(DB_NAME)
        cursor = conn.cursor()
        cursor.execute("""
            CREATE TABLE personas (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nombre TEXT NOT NULL,
                correo TEXT NOT NULL
            );
        """)
        conn.commit()
        conn.close()

# -------------------------
# Conexión a la base
# -------------------------
def get_conn():
    return sqlite3.connect(DB_NAME)

# -------------------------
# LISTAR
# -------------------------
@app.route("/personas", methods=["GET"])
def listar():
    conn = get_conn()
    cursor = conn.cursor()
    cursor.execute("SELECT id, nombre, correo FROM personas")
    datos = cursor.fetchall()
    conn.close()
    return jsonify(datos)

# -------------------------
# CREAR
# -------------------------
@app.route("/personas", methods=["POST"])
def agregar():
    data = request.json
    conn = get_conn()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO personas (nombre, correo) VALUES (?, ?)",
        (data["nombre"], data["correo"])
    )
    conn.commit()
    conn.close()
    return jsonify({"status": "ok"})

# -------------------------
# EDITAR (JSON compatible)
# -------------------------
@app.route("/editar/<int:persona_id>", methods=["POST"])
def editar(persona_id):
    data = request.json
    nombre = data["nombre"]
    correo = data["correo"]

    conn = get_conn()
    cursor = conn.cursor()
    cursor.execute(
        "UPDATE personas SET nombre=?, correo=? WHERE id=?",
        (nombre, correo, persona_id)
    )
    conn.commit()
    conn.close()

    return jsonify({"status": "ok"})

# -------------------------
# ELIMINAR
# -------------------------
@app.route("/eliminar/<int:persona_id>", methods=["POST"])
def eliminar(persona_id):
    conn = get_conn()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM personas WHERE id=?", (persona_id,))
    conn.commit()
    conn.close()
    return jsonify({"status": "ok"})

# -------------------------
# Ejecutar servidor
# -------------------------
if __name__ == "__main__":
    init_db()
    port = int(os.environ.get("PORT", 5000))  # Render asigna el puerto
    app.run(host="0.0.0.0", port=port)

