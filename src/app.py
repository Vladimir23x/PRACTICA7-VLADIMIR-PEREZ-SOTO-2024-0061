from flask import Flask
import mysql.connector
from db_config import get_db_connection

app = Flask(__name__)

@app.route('/')
def hello():
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT NOW();")
        result = cursor.fetchone()
        conn.close()
        return f"✅ Hola Mundo! Conexión a la base de datos PRACTICA7 exitosa.<br>Hora del servidor MySQL: {result[0]}"
    except Exception as e:
        return f"❌ Error al conectar a la base de datos: {e}"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
