import os
from flask import Flask, render_template, redirect, url_for, request

app = Flask(__name__, template_folder='app/templates', static_folder='app/static')

USUARIO_CORRETO = "pessoa@exemplo.com"
SENHA_CORRETA = "12345"
tentativas_falhas = 0 

@app.route('/', methods=['GET', 'POST'])
def login():
    """
    Controla a tela de login.
    """
    global tentativas_falhas
    
    if request.method == 'POST':
        email_digitado = request.form.get('email')
        senha_digitada = request.form.get('senha')

        if email_digitado == USUARIO_CORRETO and senha_digitada == SENHA_CORRETA:
            
            falhas_anteriores = tentativas_falhas
            
            tentativas_falhas = 0 
            
            return redirect(url_for('home', tentativas=falhas_anteriores))
        else:
            tentativas_falhas += 1
            
            msg_erro = "Informações incorretas!! Tente novamente."
            return render_template('login.html', erro=msg_erro, tentativas_falhas=tentativas_falhas)

    return render_template('login.html', erro=None, tentativas_falhas=tentativas_falhas)

@app.route('/home')
def home():
    """
    Controla a tela inicial após o login.
    """
    
    tentativas_args = request.args.get('tentativas', 'N/A') 
    
    user_agent = request.headers.get('User-Agent', 'Não Informado')
    host = request.headers.get('Host', 'Não Informado')
    
    return render_template('home.html', 
                             tentativas_falhas=tentativas_args,
                             user_agent=user_agent,
                             host=host,
                             args_raw=request.args 
                             )

@app.route('/logout')
def logout():
    """
    Redireciona para a tela de login.
    """
    return redirect(url_for('login'))

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 2406))
    app.run(debug=True, host='0.0.0.0', port=port)
