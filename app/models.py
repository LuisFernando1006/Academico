from django.db import models

class Cidade(models.Model):
    nome = models.CharField(
        max_length=100,
        verbose_name="Nome da cidade"
    )
    
    uf = models.CharField(
        max_length=2,
        verbose_name="UF"
    )

    def __str__(self):
        return f"{self.nome}, {self.uf}"

    class Meta:
        verbose_name = "Cidade"
        verbose_name_plural = "Cidades"

class Turma(models.Model):
    nome = models.CharField(
        max_length = 100,
        verbose_name = "Turma"
    )

    def __str__(self):
        return f"{self.nome}"
    
class Turnos(models.Model):
    nome = models.CharField(
        max_length = 100,
        verbose_name="Nome Do Turno"
    )

    def __str__(self):
        return f"{self.nome}"

    class Meta:
        verbose_name = "Turno"

class AvaliacaoTipo(models.Model):
    nome = models.CharField(
        max_length=100,
        verbose_name="Nome Da Avaliação"
    )

    def __str__(self):
        return f"{self.nome}"
    
    class Meta:
        verbose_name = "Avaliação"

class AreaSaber(models.Model):
    nome = models.CharField(
        max_length=100,
        verbose_name="Area saber"
    )

    def __str__(self):
        return f"{self.nome}"
    
    class Meta:
        verbose_name = "Area Saber"

class Ocupacao(models.Model):
    nome = models.CharField(
        max_length=100,
        verbose_name="Nome Da ocupação"
    )

    def __str__(self):
        return f"{self.nome}"
    
    class Meta:
        verbose_name = "Ocupação"


class Pessoa(models.Model):

    nome = models.CharField(max_length=100, verbose_name="Nome da Pessoa")
    pai = models.CharField(max_length=100, verbose_name="Nome do Pai")
    mae = models.CharField(max_length=100, verbose_name="Nome da Mãe")
    cpf = models.CharField(max_length=100, verbose_name="CPF da Pessoa")

    data_nasc = models.DateField(
        verbose_name="Data de Nascimento da Pessoa"
    )

    email = models.CharField(
        max_length=100,
        verbose_name="Email da Pessoa"
    )

    uf = models.CharField(
        max_length=2,
        verbose_name="UF da Pessoa"
    )

    cidade = models.ForeignKey(
        Cidade,
        on_delete=models.CASCADE,
        verbose_name="Cidade da Pessoa",
        related_name="pessoas_cidade"
    )

    ocupacao = models.ForeignKey(
        Ocupacao,
        on_delete=models.CASCADE,
        verbose_name="Ocupação",
        related_name="pessoas_ocupacao"
    )

    def __str__(self):
        return f"{self.nome}"

class InstituicaoEnsino(models.Model):
    nome = models.CharField(max_length = 100, verbose_name = "Nome Da Instituição")
    site = models.CharField(max_length = 100, verbose_name = "Site da Instituição")
    telefone = models.CharField(max_length = 100, verbose_name = "Telefone Da Instituição")
    Cidade = models.ForeignKey(Cidade, on_delete = models.CASCADE, verbose_name = "Cidade Da Instituição")

    def __str__(self):
        return f"{self.nome}, {self.site}, {self.telefone}, {self.Cidade}"

    class Meta:
        verbose_name = "Instituição De Ensino"


class Curso(models.Model):
    nome = models.CharField(max_length = 100, verbose_name = "Nome Do Curso")
    carga_horaria_total = models.IntegerField(verbose_name = "Carga Horária Total")
    duracao_total = models.IntegerField(verbose_name= "Duração Do Curso")
    area_saber = models.ForeignKey(AreaSaber, on_delete = models.CASCADE, verbose_name = "Area Do Saber")
    instituicao_Ensino = models.ForeignKey(InstituicaoEnsino, on_delete = models.CASCADE, verbose_name = "Instituição De Ensino")


    def __str__(self):
        return f"{self.nome}, {self.carga_horaria_total}, {self.duracao_total}, {self.Area_Saber},{self.instituicao_Ensino}"
    
    class Meta:
        verbose_name = "Curso"

class Disciplina(models.Model):
    nome = models.CharField(max_length = 100, verbose_name = "Nome Da Disciplina")
    Area_saber = models.ForeignKey(AreaSaber, on_delete = models.CASCADE, verbose_name = "Area Do Saber Da Disciplina")

    def __str__(self):
        return f"{self.nome}, {self.Area_saber}"
    
    class Meta:
        verbose_name = "Disciplinas"

class Matricula(models.Model):
    data_inicio = models.DateField(verbose_name = "Data de Inicio Da Matrícula")
    data_previsao_termino = models.DateField(max_length = 100, verbose_name = "Data Prevista de Término")
    instituicaoEnsino = models.ForeignKey(InstituicaoEnsino, on_delete = models.CASCADE, verbose_name = "Instituição Onde foi Feita a Matrícula")
    curso = models.ForeignKey(Curso, on_delete = models.CASCADE, verbose_name = "Curso Que A Matrícula foi Feita")
    pessoa = models.ForeignKey(Pessoa, on_delete = models.CASCADE, verbose_name = "Pessoa Matriculada")

    def __str__(self):
        return f"{self.data_inicio}, {self.data_previsao_termino}, {self.instituicaoEnsino}, {self.curso}, {self.pessoa}"
    
    class Meta:
        verbose_name = "Dados da Matrícula Da Pessoa"

class Avaliacao(models.Model):
    descricao = models.CharField(max_length = 100, verbose_name = "Descrição Da Avaliação")
    curso = models.ForeignKey(Curso, on_delete = models.CASCADE, verbose_name = "Avaliação Do curso")
    disciplina = models.ForeignKey(Disciplina, on_delete = models.CASCADE, verbose_name = "Disciplina da Avaliação")
    AvaliacaoTipo = models.ForeignKey(AvaliacaoTipo, on_delete = models.CASCADE, verbose_name = "Tipo de Avaliação")

    def __str__(self):
        return f"{self.descricao}, {self.curso}, {self.disciplina}, {self.AvaliacaoTipo}"

class Frequencia(models.Model):
    numero_faltas = models.IntegerField(verbose_name = "Quantidade De Faltas")
    curso = models.ForeignKey(Curso, on_delete = models.CASCADE, verbose_name = "Curso Do Aluno")
    disciplina = models.ForeignKey(Disciplina, on_delete = models.CASCADE, verbose_name = "Curso Do Aluno")
    pessoa = models.ForeignKey(Pessoa, on_delete = models.CASCADE, verbose_name = "Nome Do Aluno")

    def __str__(self):
        return f"{self.numero_faltas}, {self.curso}, {self.disciplina}, {self.pessoa}"
    
    class Meta:
        verbose_name = "Frequência do Aluno"

class Ocorrencia(models.Model):
    descricao = models.CharField(max_length = 999, verbose_name = "Descrição Da Ocorrência do Aluno")
    data = models.DateField(verbose_name = "Data Da Ocorrência")
    curso = models.ForeignKey(Curso, on_delete = models.CASCADE, verbose_name = "Curso Do Aluno")
    disciplina = models.ForeignKey(Disciplina, on_delete = models.CASCADE, verbose_name = "Disciplina Do Aluno")
    pessoa = models.ForeignKey(Pessoa, on_delete = models.CASCADE, verbose_name = "Aluno da Ocorrência")

    def __str__(self):
        return f"{self.descricao}, {self.data}, {self.curso}, {self.disciplina}, {self.pessoa}"

    class Meta:
        verbose_name = "Ocorrência"

class CursoDisciplina(models.Model):
    carga_horaria = models.DurationField(verbose_name = "Carga Horária")
    disciplina = models.ForeignKey(Disciplina, on_delete = models.CASCADE, verbose_name = "Disciplina")
    curso = models.ForeignKey(Curso, on_delete = models.CASCADE, verbose_name = "Curso")
    periodo = models.ForeignKey(Turnos, on_delete = models.CASCADE, verbose_name = "Turno")
    
    def __str__(self):
        return f"{self.carga_horaria}, {self.disciplina}, {self.curso}, {self.periodo}"
    
    class Meta:
        verbose_name = "Disciplinas Por Curso"


    