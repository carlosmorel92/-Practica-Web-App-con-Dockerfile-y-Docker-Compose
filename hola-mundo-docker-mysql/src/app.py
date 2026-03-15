from flask import Flask
import mysql.connector
import os

app = Flask(__name__)

def get_connection():
    conn = mysql.connector.connect(
        host=os.environ.get("DB_HOST","db"),
        user=os.environ.get("DB_USER","root"),
        password=os.environ.get("DB_PASSWORD","example"),
        database=os.environ.get("DB_NAME","testdb")
    )
    return conn

@app.route("/")
def hello():
    try:
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT 'Hola Mundo desde MySQL y Docker'")
        result = cursor.fetchone()
        conn.close()
        return f"<h1>{result[0]}</h1>"
    except Exception as e:
        return f"<h1>Error conectando a la base de datos</h1><p>{e}</p>"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)