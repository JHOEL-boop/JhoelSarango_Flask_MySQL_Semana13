from flask import Flask, render_template
from conexion.conexion import obtener_conexion

app = Flask(__name__)

@app.route("/")
def inicio():

    conexion = obtener_conexion()
    cursor = conexion.cursor()

    cursor.execute("SELECT * FROM usuarios")
    usuarios = cursor.fetchall()

    conexion.close()

    return render_template("index.html", usuarios=usuarios)

app.run(debug=True)