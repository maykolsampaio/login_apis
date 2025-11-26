from flask import Flask, request, render_template, redirect, url_for

app = Flask(__name__, template_folder="app/templates", static_folder="app/static")

USUARIO_CORRETO = "maykol@email.com"
SENHA_CORRETA = "ms"   # iniciais do nome completo


@app.route("/", methods=["GET", "POST"])
def login():

    tentativas = int(request.args.get("tentativas", 0))
    print("Tentativa via args:", tentativas)

    navegador = request.headers.get("User-Agent")
    print("Navegador usado:", navegador)

    if request.method == "POST":
        email = request.form.get("email")
        senha = request.form.get("senha")
        print("Email enviado:", email)
        print("Senha enviada:", senha)

        if email == USUARIO_CORRETO and senha == SENHA_CORRETA:
            return redirect(url_for("home", tentativas=0))
        else:
            tentativas += 1
            erro = "Credenciais incorretas! Tente novamente."
            return redirect(url_for("login", erro=erro, tentativas=tentativas))

    return render_template("login.html", tentativas=tentativas)


@app.route("/home")
def home():
    tentativas = request.args.get("tentativas", "0")
    return render_template("home.html", tentativas=tentativas)

@app.route("/logout")
def logout():
    return redirect(url_for("login", tentativas=0))


if __name__ == "__main__":
    app.run(debug=True)
