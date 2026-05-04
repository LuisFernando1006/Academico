from django.contrib import admin
from django.urls import path
from app import views

urlpatterns = [
    path('admin/', admin.site.urls),

    path('', views.IndexView.as_view(), name='index'),

    path('areasaber/', views.AreaSaberView.as_view(), name='areasaber'),
    path('avaliacao/', views.AvaliacaoView.as_view(), name='avaliacao'),
    path('avaliacaotipo/', views.AvaliacaoTipoView.as_view(), name='avaliacaotipo'),
    path('cidade/', views.CidadeView.as_view(), name='cidade'),
    path('curso/', views.CursoView.as_view(), name='curso'),
    path('cursodisciplina/', views.CursoDisciplinaView.as_view(), name='cursodisciplina'),
    path('disciplina/', views.DisciplinaView.as_view(), name='disciplina'),
    path('frequencia/', views.FrequenciaView.as_view(), name='frequencia'),
    path('instituicaoensino/', views.InstituicaoEnsinoView.as_view(), name='instituicaoensino'),
    path('matricula/', views.MatriculaView.as_view(), name='matricula'),
    path('ocorrencia/', views.OcorrenciaView.as_view(), name='ocorrencia'),
    path('ocupacao/', views.OcupacaoView.as_view(), name='ocupacao'),
    path('pessoa/', views.PessoaView.as_view(), name='pessoa'),
    path('turma/', views.TurmaView.as_view(), name='turma'),
    path('turnos/', views.TurnosView.as_view(), name='turnos'),

    # DELETE
    path('avaliacao/delete/<int:id>/', views.DeleteAvaliacao.as_view(), name='delete_avaliacao'),
    path('avaliacao_tipo/delete/<int:id>/', views.DeleteAvaliacaoTipo.as_view(), name='delete_avaliacao_tipo'),
    path('cidade/delete/<int:id>/', views.DeleteCidade.as_view(), name='delete_cidade'),
    path('curso/delete/<int:id>/', views.DeleteCurso.as_view(), name='delete_curso'),
    path('cursodisciplina/delete/<int:id>/', views.DeleteCursoDisciplina.as_view(), name='delete_cursodisciplina'),
    path('frequencia/delete/<int:id>/', views.DeleteFrequencia.as_view(), name='delete_frequencia'),
    path('instituicaoensino/delete/<int:id>/', views.DeleteInstituicaoEnsino.as_view(), name='delete_instituicaoensino'),
    path('matricula/delete/<int:id>/', views.DeleteMatricula.as_view(), name='delete_matricula'),
    path('ocorrencia/delete/<int:id>/', views.DeleteOcorrencia.as_view(), name='delete_ocorrencia'),
    path('ocupacao/delete/<int:id>/', views.DeleteOcupacao.as_view(), name='delete_ocupacao'),
    path('pessoa/delete/<int:id>/', views.DeletePessoa.as_view(), name='delete_pessoa'),
    path('turma/delete/<int:id>/', views.DeleteTurma.as_view(), name='delete_turma'),
    path('turnos/delete/<int:id>/', views.DeleteTurno.as_view(), name='delete_turno'),

    # UPDATE
    path('pessoa/update/<int:id>/', views.UpdatePessoa.as_view(), name='update_pessoa'),
    path('editar/<int:id>/', views.UpdatePessoa.as_view(), name='editar_pessoa')
]