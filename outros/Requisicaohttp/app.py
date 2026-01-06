import os
from flask import Flask, render_template, request, session

app = Flask(
    __name__,
    static_folder='app/static',
    template_folder='app/templates'
)

app.secret_key = "dsgdfsgfde23er23r"   

@app.route('/', methods=["GET", "POST"])
def login():

    if "erros" not in session:
        session["erros"] = 0

    user_agent = request.headers.get("User-Agent")
    print(f"User-Agent: {user_agent}")

    if request.args:
        print(f"Args recebidos: {request.args}")

    if request.method == "GET":
        return render_template("login.html", erro="", erros=session["erros"])

    email = request.form.get("email")
    senha = request.form.get("senha")

    if not email or not senha:
        session["erros"] += 1
        return render_template("login.html",
                               erro="Preencha todos os campos.",
                               erros=session["erros"])

    if "@" not in email or "." not in email:
        session["erros"] += 1
        return render_template("login.html",
                               erro="Email inválido.",
                               erros=session["erros"])

    if email == "admin@gmail.com" and senha == "1234":
        return render_template("home.html", erros=session["erros"])

    session["erros"] += 1
    return render_template("login.html",
                           erro="Credenciais incorretas! Tente Novamente.",
                           erros=session["erros"])


def main():
    port = int(os.environ.get("PORT", 5000))
    app.run(debug=True, host="0.0.0.0", port=port)


if __name__ == '__main__':
    main()
