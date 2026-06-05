from rest_framework import generics
from rest_framework.permissions import IsAuthenticated
from .models import Tarefa
from .serializer import TarefaSerializer


class TarefaListCreate(generics.ListCreateAPIView):
    queryset = Tarefa.objects.all()
    serializer_class = TarefaSerializer

    def get_queryset(self):
        return Tarefa.objects.filter(responsavel=self.request.user)
    
    def perform_create(self, serializer):
        serializer.save(responsavel=self.request.user)

class TarefaDetail(generics.RetrieveUpdateDestroyAPIView):
    queryset = Tarefa.objects.all()
    serializer_class = TarefaSerializer

    def get_queryset(self):
        return Tarefa.objects.filter(responsavel=self.request.user)
