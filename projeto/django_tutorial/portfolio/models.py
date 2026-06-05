from django.db import models

class certificado(models.Model):
    descricao = models.CharField(max_length=200)

class projeto(models.Model):
    opcao_tipo = (
        ('pessoal','projeto pessoal'),
        ('disciplina', 'projeto de disciplina'),
    )

    tipo = models.CharField(max_length=20, choices=opcao_tipo)
    nome =models.CharField(max_length=100)
    descricao = models.TextField()
    link_git = models.URLField(max_length=200)
    