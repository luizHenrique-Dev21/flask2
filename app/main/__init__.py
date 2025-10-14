# app/main/__init__.py

from flask import Blueprint

bp = Blueprint('main', __name__) # <-- O nome aqui deve ser 'main'

from app.main import routes