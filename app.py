from flask import Flask, render_template

app = Flask(__name__)

@app.route("/agenda")
def agenda():
    # Lista de listas: [día, materia]
    agenda_semanal = [
        ["Lunes", "Matematica"],
        ["Martes", "Lengua"],
        ["Miercoles", "Ciencias"],
        ["Jueves", "Historia"],
        ["Viernes", "Ingles"]
    ]
    return render_template("agenda.html", agenda=agenda_semanal)

if __name__ == "__main__":
    app.run(debug=True)