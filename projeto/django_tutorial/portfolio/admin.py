from django.contrib import admin
from .models import dadosPessoais, projeto, certificado




@admin.register(dadosPessoais)
class DadosPessoaisAdmin(admin.ModelAdmin):

    def has_add_permission(self, request):
            if dadosPessoais.objects.exists():
                return False
            return True
    
@admin.register(projeto)
class ProjetoAdmin(admin.ModelAdmin):
     
     list_display = ('nome', 'tipo')
     list_filter = ('tipo',)

@admin.register(certificado)
class CertificadoAdmin(admin.ModelAdmin):
     list_display = ('descricao',)