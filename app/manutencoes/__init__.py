# Em app/main/__init__.py
# app/manutencoes/__init__.py

from flask import Blueprint

bp = Blueprint('manutencoes', __name__) # <-- O nome deve ser 'manutencoes'

from app.manutencoes import routes