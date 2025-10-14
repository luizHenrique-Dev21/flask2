from flask import render_template, redirect, url_for, flash, request
from app import db
from app.manutencoes import bp
from app.models import Manutencao
from datetime import datetime
from flask_login import login_required

@bp.route('/<int:maquina_id>/nova', methods=['GET', 'POST'])
@login_required
def nova_manutencao(maquina_id):
    if request.method == 'POST':
        descricao = request.form['descricao']
        data = datetime.strptime(request.form['data'], '%Y-%m-%d')
        nova_manutencao = Manutencao(descricao=descricao, data=data, maquina_id=maquina_id)
        db.session.add(nova_manutencao)
        db.session.commit()
        flash('Manutenção registrada com sucesso!')
        return redirect(url_for('maquinas.detalhes_maquina', id=maquina_id))
    return render_template('forms.html', title='Nova Manutenção', form_title='Registrar Nova Manutenção', form_action=url_for('manutencoes.nova_manutencao', maquina_id=maquina_id))

@bp.route('/<int:id>/editar', methods=['GET', 'POST'])
@login_required
def editar_manutencao(id):
    manutencao = Manutencao.query.get_or_404(id)
    if request.method == 'POST':
        manutencao.descricao = request.form['descricao']
        manutencao.data = datetime.strptime(request.form['data'], '%Y-%m-%d')
        db.session.commit()
        flash('Manutenção atualizada com sucesso!')
        return redirect(url_for('maquinas.detalhes_maquina', id=manutencao.maquina_id))
    return render_template('forms.html', title='Editar Manutenção', form_title='Editar Manutenção', form_action=url_for('manutencoes.editar_manutencao', id=id), manutencao=manutencao)