from django.db import models


class Cidade(models.Model):
    nome = models.CharField(max_length=100, verbose_name="Nome da cidade")
    uf = models.CharField(max_length=2, verbose_name="UF")

    def __str__(self):
        return f"{self.nome}, {self.uf}"

    class Meta:
        verbose_name = "Cidade"
        verbose_name_plural = "Cidades"


class Turma(models.Model):
    nome = models.CharField(max_length=100, verbose_name="Turma")

    def __str__(self):
        return self.nome


class Turnos(models.Model):
    nome = models.CharField(max_length=100, verbose_name="Nome do Turno")

    def __str__(self):
        return self.nome

    class Meta:
        verbose_name = "Turno"


class AvaliacaoTipo(models.Model):
    nome = models.CharField(max_length=100, verbose_name="Nome da Avaliação")

    def __str__(self):
        return self.nome

    class Meta:
        verbose_name = "Avaliação"


class AreaSaber(models.Model):
    nome = models.CharField(max_length=100, verbose_name="Área do saber")

    def __str__(self):
        return self.nome

    class Meta:
        verbose_name = "Área do Saber"


class Ocupacao(models.Model):
    nome = models.CharField(max_length=100, verbose_name="Nome da ocupação")

    def __str__(self):
        return self.nome

    class Meta:
        verbose_name = "Ocupação"


class Pessoa(models.Model):
    nome = models.CharField(max_length=100, verbose_name="Nome da Pessoa")
    pai = models.CharField(max_length=100, verbose_name="Nome do Pai")
    mae = models.CharField(max_length=100, verbose_name="Nome da Mãe")
    cpf = models.CharField(max_length=100, verbose_name="CPF da Pessoa")

    data_nasc = models.DateField(verbose_name="Data de Nascimento da Pessoa")

    email = models.CharField(max_length=100, verbose_name="Email da Pessoa")
    uf = models.CharField(max_length=2, verbose_name="UF da Pessoa")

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
        return self.nome


class InstituicaoEnsino(models.Model):
    nome = models.CharField(max_length=100, verbose_name="Nome da Instituição")
    site = models.CharField(max_length=100, verbose_name="Site da Instituição")
    telefone = models.CharField(max_length=100, verbose_name="Telefone da Instituição")

    # ⚠️ mantive "Cidade" para não quebrar seu banco
    Cidade = models.ForeignKey(
        Cidade,
        on_delete=models.CASCADE,
        verbose_name="Cidade da Instituição"
    )

    def __str__(self):
        return f"{self.nome}"  # simplificado


class Curso(models.Model):
    nome = models.CharField(max_length=100, verbose_name="Nome do Curso")
    carga_horaria_total = models.IntegerField(verbose_name="Carga Horária Total")
    duracao_total = models.IntegerField(verbose_name="Duração do Curso")

    area_saber = models.ForeignKey(
        AreaSaber,
        on_delete=models.CASCADE,
        verbose_name="Área do Saber"
    )

    instituicao_Ensino = models.ForeignKey(
        InstituicaoEnsino,
        on_delete=models.CASCADE,
        verbose_name="Instituição de Ensino"
    )

    def __str__(self):
        return f"{self.nome}, {self.area_saber}, {self.instituicao_Ensino}"

    class Meta:
        verbose_name = "Curso"


class Disciplina(models.Model):
    nome = models.CharField(max_length=100, verbose_name="Nome da Disciplina")

    # ⚠️ mantive nome original para não quebrar banco
    Area_saber = models.ForeignKey(
        AreaSaber,
        on_delete=models.CASCADE,
        verbose_name="Área do Saber da Disciplina"
    )

    def __str__(self):
        return f"{self.nome}, {self.Area_saber}"

    class Meta:
        verbose_name = "Disciplina"


class Matricula(models.Model):
    data_inicio = models.DateField(verbose_name="Data de Início")
    data_previsao_termino = models.DateField(verbose_name="Data de Término")

    instituicaoEnsino = models.ForeignKey(
        InstituicaoEnsino,
        on_delete=models.CASCADE
    )

    curso = models.ForeignKey(Curso, on_delete=models.CASCADE)
    pessoa = models.ForeignKey(Pessoa, on_delete=models.CASCADE)

    def __str__(self):
        return f"{self.pessoa} - {self.curso}"


class Avaliacao(models.Model):
    descricao = models.CharField(max_length=100)

    curso = models.ForeignKey(Curso, on_delete=models.CASCADE)
    disciplina = models.ForeignKey(Disciplina, on_delete=models.CASCADE)

    # ⚠️ mantido para não quebrar
    AvaliacaoTipo = models.ForeignKey(
        AvaliacaoTipo,
        on_delete=models.CASCADE
    )

    def __str__(self):
        return f"{self.descricao}"


class Frequencia(models.Model):
    numero_faltas = models.IntegerField()

    curso = models.ForeignKey(Curso, on_delete=models.CASCADE)
    disciplina = models.ForeignKey(Disciplina, on_delete=models.CASCADE)
    pessoa = models.ForeignKey(Pessoa, on_delete=models.CASCADE)

    def __str__(self):
        return f"{self.pessoa} - {self.numero_faltas} faltas"

    class Meta:
        verbose_name = "Frequência"


class Ocorrencia(models.Model):
    descricao = models.CharField(max_length=999)
    data = models.DateField()

    curso = models.ForeignKey(Curso, on_delete=models.CASCADE)
    disciplina = models.ForeignKey(Disciplina, on_delete=models.CASCADE)
    pessoa = models.ForeignKey(Pessoa, on_delete=models.CASCADE)

    def __str__(self):
        return f"{self.descricao}"

    class Meta:
        verbose_name = "Ocorrência"


class CursoDisciplina(models.Model):
    carga_horaria = models.DurationField()

    disciplina = models.ForeignKey(Disciplina, on_delete=models.CASCADE)
    curso = models.ForeignKey(Curso, on_delete=models.CASCADE)

    periodo = models.ForeignKey(
        Turnos,  # mantido igual ao seu model
        on_delete=models.CASCADE
    )

    def __str__(self):
        return f"{self.disciplina} - {self.curso}"

    class Meta:
        verbose_name = "Disciplinas por Curso"