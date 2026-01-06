from flask import Flask, request, render_template, jsonify

app = Flask(__name__)

usuarios = {
    "admin": {"senha": "1234", "email": "admin@email.com"}
}

@app.route("/", methods=["GET"])
def login_page():
    return render_template("login.html")

@app.route("/login", methods=["POST"])
def login():
    user = request.form.get("username")
    senha = request.form.get("password")

    if user in usuarios and usuarios[user]["senha"] == senha:
        return f"<h1>Bem-vindo, {user}!</h1>"
    return "<h1>Usuário ou senha inválidos.</h1>"

@app.route("/user/<username>", methods=["GET"])
def get_user(username):
    if username not in usuarios:
        return jsonify({"erro": "Usuário não encontrado"}), 404
    return jsonify(usuarios[username])

@app.route("/user/<username>", methods=["PUT"])
def update_user(username):
    if username not in usuarios:
        return jsonify({"erro": "Usuário não existe"}), 404

    data = request.json
    usuarios[username] = {
        "senha": data.get("senha", ""),
        "email": data.get("email", "")
    }
    return jsonify({"msg": "Usuário atualizado", "user": usuarios[username]})

@app.route("/user/<username>", methods=["PATCH"])
def patch_user(username):
    if username not in usuarios:
        return jsonify({"erro": "Usuário não existe"}), 404

    data = request.json
    usuarios[username].update(data)
    return jsonify({"msg": "Campos atualizados", "user": usuarios[username]})

@app.route("/user/<username>", methods=["DELETE"])
def delete_user(username):
    if username not in usuarios:
        return jsonify({"erro": "Usuário não existe"}), 404

    del usuarios[username]
    return jsonify({"msg": "Usuário deletado"})

if __name__ == "__main__":
    app.run(debug=True)
