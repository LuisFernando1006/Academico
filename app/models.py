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

class Turnos(models.Model):
    nome = models.CharField(
        max_lenght = 100,
        verbose_name="Nome Do Turno"
    )

    def __str__(self):
        return f"{self.nome}"

    class Meta:
        verbose_name = "Turno"

class AvaliacaoTipo(models.Model):
    nome = models.CharField(
        max_lenght=100,
        verbose_name="Nome Da Avaliação"
    )

    def __str__(self):
        return f"{self.nome}"
    
    class Meta:
        verbose_name = "Avaliação"

class AreaSaber(models.Model):
    nome = models.CharField(
        max_lenght=100,
        verbose_name="Area saber"
    )

    def __str__(self):
        return f"{self.nome}"
    
    class Meta:
        verbose_name = "Area Saber"

class Ocupacao(models.Model):
    nome = models.CharField(
        max_lenght=100,
        verbose_name="Nome Da ocupação"
    )

    def __str__(self):
        return f"{self.nome}"
    
    class Meta:
        verbose_name = "Ocupação"


class Pessoa(models.Model):
    nome = models.CharField(max_lenght = 100, verbose_name="Nome Da Pessoa")
    pai = models.CharField(max_lenght = 100, verbose_name="Nome Do Pai")
    mae = models.CharField(max_lenght = 100, verbose_name="Nome Da Mãe")
    cpf = models.CharField(max_lenght = 11, verbose_name="CPF Da Pessoa")
    data_nasc = models.CharField(max_lenght = 8, verbose_name="Data de NAscimento Da Pessoa")
    nome = models.CharField(max_lenght = 100, verbose_name="Email Da pesoa")
    uf = models.CharField(max_lenght=2, verbose_name = "Cidade Da Pessoa")

