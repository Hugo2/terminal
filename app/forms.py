from flask_wtf import FlaskForm
from wtforms import StringField, IntegerField, SubmitField
from wtforms.validators import DataRequired, Email, NumberRange

class AlunoForm(FlaskForm):

    nome = StringField(
        'Nome',
        validators=[DataRequired()]
    )

    email = StringField(
        'Email',
        validators=[
            DataRequired(),
            Email()
        ]
    )

    idade = IntegerField(
        'Idade',
        validators=[
            DataRequired(),
            NumberRange(min=0)
        ]
    )

    sexo = StringField(
        'Sexo',
        validators=[DataRequired()]
    )

    matricula = StringField(
        'Matrícula',
        validators=[DataRequired()]
    )

    cpf = StringField(
        'CPF',
        validators=[DataRequired()]
    )

    submit = SubmitField('Cadastrar')