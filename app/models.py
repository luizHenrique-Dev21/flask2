# app/models.py

from app import db, bcrypt # 1. Importe o objeto bcrypt que criamos
from flask_login import UserMixin


class User(UserMixin, db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(64), index=True, unique=True)
    password_hash = db.Column(db.String(128)) 

    # 2. Modifique a função set_password
    def set_password(self, password):
        self.password_hash = bcrypt.generate_password_hash(password).decode('utf-8')

    # 3. Modifique a função check_password
    def check_password(self, password):
        return bcrypt.check_password_hash(self.password_hash, password)

    def __repr__(self):
        return f'<User {self.username}>'

# O resto do arquivo (Maquina, Manutencao) continua igual...
    
class Maquina(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(64), index=True, unique=True)
    descricao = db.Column(db.String(120))
    manutencoes = db.relationship('Manutencao', backref='maquina', lazy='dynamic')

    def __repr__(self):
        return f'<Maquina {self.nome}>'

class Manutencao(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    descricao = db.Column(db.String(140))
    data = db.Column(db.DateTime, index=True)
    maquina_id = db.Column(db.Integer, db.ForeignKey('maquina.id'))

    def __repr__(self):
        return f'<Manutencao {self.descricao}>'