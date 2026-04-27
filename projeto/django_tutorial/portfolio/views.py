from django.shortcuts import render, redirect
from .models import dadosPessoais, certificado, projeto







def contato(request):
    return render(request, 'portfolio/contato.html')


def home(request):
    meu_dadosPessoais, _ = dadosPessoais.objects.get_or_create(id=1)

    meu_certificado = certificado.objects.all()
    meu_projeto = projeto.objects.all().order_by('tipo')


    if request.method == 'POST':
        nova_foto = request.FILES.get('foto')

        if nova_foto:
            if meu_dadosPessoais.foto:
                meu_dadosPessoais.foto.delete(save=False)
            
            meu_dadosPessoais.foto = nova_foto
            meu_dadosPessoais.save()

            return redirect('/portfolio/')
        
    contexto = {
        'dadosPessoais': meu_dadosPessoais,
        'certificados': meu_certificado,
        'projetos': meu_projeto
    }

    return render(request, 'portfolio/home.html', contexto)

def projetos(request):
    # Agora a página de projetos também recebe os dados do banco!
    meu_projeto = projeto.objects.all().order_by('tipo')
    
    contexto = {
        'projetos': meu_projeto
    }
    return render(request, 'portfolio/projetos.html', contexto)