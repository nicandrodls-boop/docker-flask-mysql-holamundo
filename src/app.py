from flask import Flask
import mysql.connector
from mysql.connector import Error
from config import DB_CONFIG

app = Flask(__name__)

@app.route('/')
def hola_mundo():
    try:
        connection = mysql.connector.connect(**DB_CONFIG)
        if connection.is_connected():
            cursor = connection.cursor()
            cursor.execute("SELECT DATABASE();")
            db_name = cursor.fetchone()[0]
            return f"¡Hola Mundo! Conectado a la base de datos: {db_name}"
    except Error as e:
        return f"Error al conectar a MySQL: {e}"
    finally:
        if connection.is_connected():
            cursor.close()
            connection.close()

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)

