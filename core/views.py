from rest_framework import viewsets, permissions
from rest_framework.exceptions import NotFound
from django.contrib.auth.models import User
from .models import Evento, Cliente, Ingresso, Notificacao
from .serializers import (
    EventoSerializer, ClienteSerializer, 
    IngressoSerializer, NotificacaoSerializer,
    UserSerializer
)

class EventoViewSet(viewsets.ModelViewSet):
    queryset = Evento.objects.all()
    serializer_class = EventoSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

class ClienteViewSet(viewsets.ModelViewSet):
    queryset = Cliente.objects.all()
    serializer_class = ClienteSerializer
    permission_classes = [permissions.IsAuthenticated]

class IngressoViewSet(viewsets.ModelViewSet):
    queryset = Ingresso.objects.all()
    serializer_class = IngressoSerializer
    permission_classes = [permissions.IsAuthenticated]

    def perform_create(self, serializer):
        # Verifica se o usuário tem cliente, se não, cria um
        try:
            cliente = self.request.user.cliente
        except Cliente.DoesNotExist:
            # Cria um cliente automaticamente para o usuário
            cliente = Cliente.objects.create(
                usuario=self.request.user,
                cpf="00000000000",  # CPF padrão, pode ser atualizado depois
                telefone="0000000000",
                data_nascimento="2000-01-01"
            )
        serializer.save(cliente=cliente)

    def get_queryset(self):
        if self.request.user.is_authenticated:
            try:
                # Tenta obter os ingressos do cliente do usuário
                return Ingresso.objects.filter(cliente=self.request.user.cliente)
            except Cliente.DoesNotExist:
                # Se o usuário não tem cliente, retorna lista vazia
                return Ingresso.objects.none()
        return Ingresso.objects.none()

class NotificacaoViewSet(viewsets.ModelViewSet):
    queryset = Notificacao.objects.all()
    serializer_class = NotificacaoSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        if self.request.user.is_authenticated:
            try:
                # Tenta obter as notificações do cliente do usuário
                return Notificacao.objects.filter(cliente=self.request.user.cliente)
            except Cliente.DoesNotExist:
                # Se o usuário não tem cliente, retorna lista vazia
                return Notificacao.objects.none()
        return Notificacao.objects.none()