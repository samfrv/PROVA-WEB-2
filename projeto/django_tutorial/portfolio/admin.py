from django.contrib import admin
from .models import projeto, certificado
from core.models import Pessoal

@admin.register(Pessoal)
class PessoalAdmin(admin.ModelAdmin):
    list_display = ('nome', 'curso', 'usuario')

@admin.register(projeto)
class ProjetoAdmin(admin.ModelAdmin):
     
     list_display = ('nome', 'tipo')
     list_filter = ('tipo',)

@admin.register(certificado)
class CertificadoAdmin(admin.ModelAdmin):
     list_display = ('descricao',)