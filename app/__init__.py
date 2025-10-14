# app/__init__.py

from flask import Flask
from config import Config
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager 
from flask_bcrypt import Bcrypt

db = SQLAlchemy()
login = LoginManager() # Crie a instância do LoginManager
bcrypt = Bcrypt()
login.login_view = 'auth.login' # Informe qual é a rota de login

def create_app(config_class=Config):
    app = Flask(__name__)
    app.config.from_object(config_class)

    db.init_app(app)
    login.init_app(app) # Inicialize o LoginManager com o app
    bcrypt.init_app(app)

    # ... registro dos outros blueprints (main, maquinas) ...
    from app.main import bp as main_bp
    app.register_blueprint(main_bp)

    from app.maquinas import bp as maquinas_bp
    app.register_blueprint(maquinas_bp, url_prefix='/maquinas')

    from app.manutencoes import bp as manutencoes_bp
    app.register_blueprint(manutencoes_bp, url_prefix='/manutencoes')
    
    # Adicione o registro do novo blueprint
    from app.auth import bp as auth_bp
    app.register_blueprint(auth_bp, url_prefix='/auth')

    return app

# Adicione esta importação e a função user_loader no final do arquivo
from app.models import User # Importa a classe User diretamente

@login.user_loader
def load_user(id):
    return User.query.get(int(id))