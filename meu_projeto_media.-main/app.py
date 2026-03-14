from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():

    media = None
    resultado = None

    if request.method == "POST":
        n1 = float(request.form["nota1"])
        n2 = float(request.form["nota2"])
        n3 = float(request.form["nota3"])

        media = (n1 + n2 + n3) / 3

        if media >= 7:
            resultado = "Aprovado"
        else:
            resultado = "Reprovado"

    return render_template("index.html", media=media, resultado=resultado)


if __name__ == "__main__":
    app.run(debug=True)
