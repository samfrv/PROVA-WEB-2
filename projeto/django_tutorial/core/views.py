from django.shortcuts import render
from rest_framework import generics
from rest_framework.permissions import IsAuthenticated
from .models import Pessoal
from .serializers import PessoalSerializer
from rest_framework_simplejwt.authentication import JWTAuthentication




def home(request):
   
    return render(request, 'portfolio/home.html')


class PerfilDetail(generics.RetrieveUpdateAPIView):

    serializer_class = PessoalSerializer
    permission_classes = [IsAuthenticated]
    authentication_classes = [JWTAuthentication]

    def get_object(self):
      
        perfil, created = Pessoal.objects.get_or_create(
            usuario=self.request.user,
            defaults={'nome': self.request.user.username},
        )
        return perfil