from django.shortcuts import render, redirect, get_object_or_404
from .models import *
from django.views import View
from django.contrib import messages
from .forms import PessoaForm


class IndexView(View):
    def get(self, request, *args, **kwargs):
        pessoas = Pessoa.objects.all()

        return render(request, 'index.html', {
            'pessoas': pessoas
        })


class AreaSaberView(View):
    def get(self, request, *args, **kwargs):
        areas_saberes = AreaSaber.objects.all()
        return render(request, 'AreaSaber.html', {
            'areas_saberes': areas_saberes
        })


class AvaliacaoView(View):
    def get(self, request, *args, **kwargs):
        avaliacoes = Avaliacao.objects.all()
        return render(request, 'Avaliacao.html', {
            'avaliacoes': avaliacoes
        })


class AvaliacaoTipoView(View):
    def get(self, request, *args, **kwargs):
        tipos_avaliacao = AvaliacaoTipo.objects.all()
        return render(request, 'AvaliacaoTipo.html', {
            'tipos_avaliacao': tipos_avaliacao
        })


class CidadeView(View):
    def get(self, request, *args, **kwargs):
        cidades = Cidade.objects.all()
        return render(request, 'Cidade.html', {
            'cidades': cidades
        })


class CursoView(View):
    def get(self, request, *args, **kwargs):
        cursos = Curso.objects.all()
        return render(request, 'Curso.html', {
            'cursos': cursos
        })


class CursoDisciplinaView(View):
    def get(self, request, *args, **kwargs):
        cursos_disciplinas = CursoDisciplina.objects.all()
        return render(request, 'CursoDisciplina.html', {
            'cursos_disciplinas': cursos_disciplinas
        })


class DisciplinaView(View):
    def get(self, request, *args, **kwargs):
        disciplinas = Disciplina.objects.all()
        return render(request, 'Disciplina.html', {
            'disciplinas': disciplinas
        })


class FrequenciaView(View):
    def get(self, request, *args, **kwargs):
        frequencias = Frequencia.objects.all()
        return render(request, 'Frequencia.html', {
            'frequencias': frequencias
        })


class InstituicaoEnsinoView(View):
    def get(self, request, *args, **kwargs):
        instituicoes = InstituicaoEnsino.objects.all()
        return render(request, 'InstituicaoEnsino.html', {
            'instituicoes': instituicoes
        })


class MatriculaView(View):
    def get(self, request, *args, **kwargs):
        matriculas = Matricula.objects.all()
        return render(request, 'Matricula.html', {
            'matriculas': matriculas
        })


class OcorrenciaView(View):
    def get(self, request, *args, **kwargs):
        ocorrencias = Ocorrencia.objects.all()
        return render(request, 'Ocorrencia.html', {
            'ocorrencias': ocorrencias
        })


class OcupacaoView(View):
    def get(self, request, *args, **kwargs):
        ocupacoes = Ocupacao.objects.all()
        return render(request, 'Ocupacao.html', {
            'ocupacoes': ocupacoes
        })


class PessoaView(View):
    def get(self, request, *args, **kwargs):
        pessoas = Pessoa.objects.all()
        return render(request, 'Pessoa.html', {
            'pessoas': pessoas
        })


class TurmaView(View):
    def get(self, request, *args, **kwargs):
        turmas = Turma.objects.all()
        return render(request, 'Turma.html', {
            'turmas': turmas
        })


class TurnosView(View):
    def get(self, request, *args, **kwargs):
        turnos = Turnos.objects.all()
        return render(request, 'Turnos.html', {
            'turnos': turnos
        })

class DeleteAreaSaber(View):

    def get(self, request, id, *args, **kwargs):

        areasaber = AreaSaber.objects.get(id=id)

        areasaber.delete()

        messages.success(
            request,
            'Área do Saber excluída com sucesso!'
        )

        return redirect('areasaber')

class DeleteAvaliacao(View):

    def get(self, request, id, *args, **kwargs):
        obj = get_object_or_404(Avaliacao, id=id)
        obj.delete()
        messages.success(request, 'Avaliação excluída com sucesso!')
        return redirect('avaliacao')
    
class DeleteAvaliacaoTipo(View):

    def get(self, request, id, *args, **kwargs):
        obj = get_object_or_404(AvaliacaoTipo, id=id)
        obj.delete()
        messages.success(request, 'Tipo de Avaliação excluído com sucesso!')
        return redirect('avaliacao_tipo')


class DeleteCidade(View):

    def get(self, request, id, *args, **kwargs):
        obj = get_object_or_404(Cidade, id=id)
        obj.delete()
        messages.success(request, 'Cidade excluída com sucesso!')
        return redirect('cidade')

class DeleteCurso(View):

    def get(self, request, id, *args, **kwargs):
        obj = get_object_or_404(Curso, id=id)
        obj.delete()
        messages.success(request, 'Curso excluído com sucesso!')
        return redirect('curso')


class DeleteCursoDisciplina(View):

    def get(self, request, id, *args, **kwargs):
        obj = get_object_or_404(CursoDisciplina, id=id)
        obj.delete()
        messages.success(request, 'Curso Disciplina excluído com sucesso!')
        return redirect('cursodisciplina')


class DeleteFrequencia(View):

    def get(self, request, id, *args, **kwargs):
        obj = get_object_or_404(Frequencia, id=id)
        obj.delete()
        messages.success(request, 'Frequência excluída com sucesso!')
        return redirect('frequencia')


class DeleteInstituicaoEnsino(View):

    def get(self, request, id, *args, **kwargs):
        obj = get_object_or_404(InstituicaoEnsino, id=id)
        obj.delete()
        messages.success(request, 'Instituição de Ensino excluída com sucesso!')
        return redirect('instituicaoensino')


class DeleteMatricula(View):

    def get(self, request, id, *args, **kwargs):
        obj = get_object_or_404(Matricula, id=id)
        obj.delete()
        messages.success(request, 'Matrícula excluída com sucesso!')
        return redirect('matricula')


class DeleteOcorrencia(View):

    def get(self, request, id, *args, **kwargs):
        obj = get_object_or_404(Ocorrencia, id=id)
        obj.delete()
        messages.success(request, 'Ocorrência excluída com sucesso!')
        return redirect('ocorrencia')


class DeleteOcupacao(View):

    def get(self, request, id, *args, **kwargs):
        obj = get_object_or_404(Ocupacao, id=id)
        obj.delete()
        messages.success(request, 'Ocupação excluída com sucesso!')
        return redirect('ocupacao')


class DeletePessoa(View):

    def get(self, request, id, *args, **kwargs):
        obj = get_object_or_404(Pessoa, id=id)
        obj.delete()
        messages.success(request, 'Pessoa excluída com sucesso!')
        return redirect('pessoa')
    


class DeleteTurma(View):

    def get(self, request, id, *args, **kwargs):
        obj = get_object_or_404(Turma, id=id)
        obj.delete()
        messages.success(request, 'Turma excluída com sucesso!')
        return redirect('turma')


class DeleteTurno(View):

    def get(self, request, id, *args, **kwargs):
        obj = get_object_or_404(Turno, id=id)
        obj.delete()
        messages.success(request, 'Turno excluído com sucesso!')
        return redirect('turno')

class UpdatePessoa(View):

    def get(self, request, id, *args, **kwargs):
        pessoa = get_object_or_404(Pessoa, id=id)
        form = PessoaForm(instance=pessoa)

        return render(request, 'PessoaUpdate.html', {
            'form': form
        })

    def post(self, request, id, *args, **kwargs):
        pessoa = get_object_or_404(Pessoa, id=id)
        form = PessoaForm(request.POST, instance=pessoa)

        if form.is_valid():
            form.save()
            return redirect('pessoa')

        return render(request, 'PessoaUpdate.html', {
            'form': form
        })



