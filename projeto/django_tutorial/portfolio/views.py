from django.shortcuts import render, redirect
from .models import certificado, projeto
from core.models import Pessoal





def contato(request):
    return render(request, 'portfolio/contato.html')


def home(request):
    meu_perfil, _ = Pessoal.objects.get_or_create(id=1)

    meu_certificado = certificado.objects.all()
    meu_projeto = projeto.objects.all().order_by('tipo')
        
    contexto = {
        'dadosPessoais': meu_perfil,
        'certificados': meu_certificado,
        'projetos': meu_projeto
    }

    return render(request, 'portfolio/home.html', contexto)

def projetos(request):
   
    meu_projeto = projeto.objects.all().order_by('tipo')
    
    contexto = {
        'projetos': meu_projeto
    }
    return render(request, 'portfolio/projetos.html', contexto)