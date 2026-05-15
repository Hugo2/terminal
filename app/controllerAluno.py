from app.models import Student

class AlunoController:

    alunos = []

    @classmethod
    def adicionar_aluno(
        cls,
        nome,
        email,
        idade,
        sexo,
        matricula,
        cpf
    ):

        aluno = Student(
            nome,
            email,
            idade,
            sexo,
            matricula,
            cpf
        )

        cls.alunos.append(aluno)

    @classmethod
    def listar_alunos(cls):

        lista = []

        for aluno in cls.alunos:

            lista.append({
                "nome": aluno.nome,
                "email": aluno.email,
                "matricula": aluno.matricula
            })

        return lista