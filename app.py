from flask import Flask, request, render_template, redirect, url_for, session

app = Flask(__name__, template_folder="app/templates", static_folder="app/static")
app.secret_key = "1234567890"  # Importante para a segurança da sessão

USUARIO_CORRETO = "maykol@email.com"
SENHA_CORRETA = "ms"   # iniciais do nome completo


@app.route("/", methods=["GET", "POST"])
def login():
    if 'logged_in' in session and session['logged_in']:
        return redirect(url_for('home'))

    navegador = request.headers.get("User-Agent")
    print("Navegador usado:", navegador)

    if request.method == "POST":
        email = request.form.get("email")
        senha = request.form.get("senha")
        print("Email enviado:", email)
        print("Senha enviada:", senha)

        if "tentativas" not in session:
            session["tentativas"] = 0

        if email == USUARIO_CORRETO and senha == SENHA_CORRETA:
            session['logged_in'] = True
            session['email'] = email
            # Reset tentativas on successful login, or pass the current count
            return redirect(url_for("home", tentativas=session["tentativas"]))
        else:
            session["tentativas"] += 1
            erro = "Credenciais incorretas! Tente novamente."
            return render_template("login.html", erro=erro, tentativas=session["tentativas"])
    
    return render_template("login.html", tentativas=session.get("tentativas", 0))


@app.route("/home")
def home():
    if not session.get('logged_in'):
        return redirect(url_for('login'))

    headers = request.headers
    args = request.args
    body = request.data.decode('utf-8') if request.data else "Nenhum conteúdo no corpo da requisição."
    return render_template("home.html",
                           headers=headers,
                           args=args,
                           body=body
                           )

@app.route("/logout")
def logout():
    session.pop('logged_in', None)
    session.pop('email', None)
    return redirect(url_for("login"))


if __name__ == "__main__":
    app.run(debug=True)
