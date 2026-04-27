from django.contrib import admin
from django.urls import path
from app.views import *

urlpatterns = [
    path('admin/', admin.site.urls),

    path('', IndexView.as_view(), name='index'),

    path('areasaber/', AreaSaberView.as_view(), name='areasaber'),

    path('avaliacao/', AvaliacaoView.as_view(), name='avaliacao'),

    path('avaliacaotipo/', AvaliacaoTipoView.as_view(), name='avaliacaotipo'),

    path('cidade/', CidadeView.as_view(), name='cidade'),

    path('curso/', CursoView.as_view(), name='curso'),

    path('cursodisciplina/', CursoDisciplinaView.as_view(), name='cursodisciplina'),

    path('disciplina/', DisciplinaView.as_view(), name='disciplina'),

    path('frequencia/', FrequenciaView.as_view(), name='frequencia'),

    path('instituicaoensino/', InstituicaoEnsinoView.as_view(), name='instituicaoensino'),

    path('matricula/', MatriculaView.as_view(), name='matricula'),

    path('ocorrencia/', OcorrenciaView.as_view(), name='ocorrencia'),

    path('ocupacao/', OcupacaoView.as_view(), name='ocupacao'),

    path('pessoa/', PessoaView.as_view(), name='pessoa'),

    path('turma/', TurmaView.as_view(), name='turma'),

    path('turnos/', TurnosView.as_view(), name='turnos'),

       # DELETE AVALIACAO
    path(
        'avaliacao/delete/<int:id>/',
        DeleteAvaliacao.as_view(),
        name='delete_avaliacao'
    ),

    # DELETE AVALIACAO TIPO
    path(
        'avaliacao_tipo/delete/<int:id>/',
        DeleteAvaliacaoTipo.as_view(),
        name='delete_avaliacao_tipo'
    ),

    # DELETE CIDADE
    path(
        'cidade/delete/<int:id>/',
        DeleteCidade.as_view(),
        name='delete_cidade'
    ),

    # DELETE CURSO
    path(
        'curso/delete/<int:id>/',
        DeleteCurso.as_view(),
        name='delete_curso'
    ),

    # DELETE CURSO DISCIPLINA
    path(
        'cursodisciplina/delete/<int:id>/',
        DeleteCursoDisciplina.as_view(),
        name='delete_cursodisciplina'
    ),

    # DELETE FREQUENCIA
    path(
        'frequencia/delete/<int:id>/',
        DeleteFrequencia.as_view(),
        name='delete_frequencia'
    ),

    # DELETE INSTITUICAO ENSINO
    path(
        'instituicaoensino/delete/<int:id>/',
        DeleteInstituicaoEnsino.as_view(),
        name='delete_instituicaoensino'
    ),

    # DELETE MATRICULA
    path(
        'matricula/delete/<int:id>/',
        DeleteMatricula.as_view(),
        name='delete_matricula'
    ),

    # DELETE OCORRENCIA
    path(
        'ocorrencia/delete/<int:id>/',
        DeleteOcorrencia.as_view(),
        name='delete_ocorrencia'
    ),

    # DELETE OCUPACAO
    path(
        'ocupacao/delete/<int:id>/',
        DeleteOcupacao.as_view(),
        name='delete_ocupacao'
    ),

    # DELETE PESSOA
    path(
        'pessoa/delete/<int:id>/',
        DeletePessoa.as_view(),
        name='delete_pessoa'
    ),

    # DELETE TURMA
    path(
        'turma/delete/<int:id>/',
        DeleteTurma.as_view(),
        name='delete_turma'
    ),

    # DELETE TURNO
    path(
        'turno/delete/<int:id>/',
        DeleteTurno.as_view(),
        name='delete_turno'
    ),
]