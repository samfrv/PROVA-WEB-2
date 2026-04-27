from django.db import models

class dadosPessoais(models.Model):
    nome = models.CharField(max_length=255)
    descricao = models.TextField()
    curso = models.CharField(max_length=255)
    periodo = models.CharField(max_length=255)
    email = models.EmailField()
    git = models.URLField()
    linked = models.URLField()
    foto = models.ImageField(upload_to='foto_perfil', blank=True, null=True)

    def save(self, *args, **kwargs):
        self.id = 1
        super(dadosPessoais, self).save(*args, **kwargs)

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
    