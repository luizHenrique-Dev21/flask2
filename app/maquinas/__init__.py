# app/maquinas/__init__.py

from flask import Blueprint

bp = Blueprint('maquinas', __name__) # <-- O nome deve ser 'maquinas'

from app.maquinas import routes