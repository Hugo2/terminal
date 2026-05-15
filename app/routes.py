from flask import render_template, redirect, url_for

from app import app
from app.forms import AlunoForm
from app.controllerAluno import AlunoController


@app.route('/')
def home():

    return render_template('index.html')


@app.route('/cadastro', methods=['GET', 'POST'])
def cadastro():

    form = AlunoForm()

    if form.validate_on_submit():

        AlunoController.adicionar_aluno(
            form.nome.data,
            form.email.data,
            form.idade.data,
            form.sexo.data,
            form.matricula.data,
            form.cpf.data
        )

        return redirect(url_for('alunos'))

    return render_template(
        'cadastro.html',
        form=form
    )


@app.route('/alunos')
def alunos():

    lista = AlunoController.listar_alunos()

    return render_template(
        'alunos.html',
        alunos=lista
    )