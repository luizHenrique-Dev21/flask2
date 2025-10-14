# run.py

from app import create_app, db
from app.models import Maquina, Manutencao

app = create_app()

@app.shell_context_processor
def make_shell_context():
    return {'db': db, 'Maquina': Maquina, 'Manutencao': Manutencao}

# ADICIONE ESTA FUNÇÃO:
@app.cli.command('init-db')
def init_db_command():
    """Cria as tabelas do banco de dados."""
    db.create_all()
    print('Banco de dados inicializado.')