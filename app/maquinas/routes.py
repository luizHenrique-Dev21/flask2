from flask import render_template, redirect, url_for, flash, request
from app import db
from app.maquinas import bp
from app.models import Maquina
from datetime import datetime
from flask_login import login_required

@bp.route('/lista')
@login_required
def lista_maquinas():
    maquinas = Maquina.query.all()
    return render_template('maquinas.html', maquinas=maquinas)

@bp.route('/<int:id>')
@login_required
def detalhes_maquina(id):
    maquina = Maquina.query.get_or_404(id)
    return render_template('detalhes_maquina.html', maquina=maquina)

@bp.route('/nova', methods=['GET', 'POST'])
@login_required
def nova_maquina():
    if request.method == 'POST':
        nome = request.form['nome']
        descricao = request.form['descricao']
        nova_maquina = Maquina(nome=nome, descricao=descricao)
        db.session.add(nova_maquina)
        db.session.commit()
        flash('Máquina cadastrada com sucesso!')
        return redirect(url_for('maquinas.lista_maquinas'))
    return render_template('forms.html', title='Nova Máquina', form_title='Cadastrar Nova Máquina', form_action=url_for('maquinas.nova_maquina'))

@bp.route('/<int:id>/editar', methods=['GET', 'POST'])
@login_required
def editar_maquina(id):
    maquina = Maquina.query.get_or_404(id)
    if request.method == 'POST':
        maquina.nome = request.form['nome']
        maquina.descricao = request.form['descricao']
        db.session.commit()
        flash('Máquina atualizada com sucesso!')
        return redirect(url_for('maquinas.lista_maquinas'))
    return render_template('forms.html', title='Editar Máquina', form_title='Editar Máquina', form_action=url_for('maquinas.editar_maquina', id=id), maquina=maquina)