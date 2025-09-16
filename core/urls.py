from django.urls import path
from . import views



urlpatterns = [
    # Eventos
    path('eventos/', views.EventoListCreateView.as_view(), name='evento-list'),
    path('eventos/<int:pk>/', views.EventoDetailView.as_view(), name='evento-detail'),
    
    # Clientes
    path('clientes/', views.ClienteListCreateView.as_view(), name='cliente-list'),
    path('clientes/<int:pk>/', views.ClienteDetailView.as_view(), name='cliente-detail'),
    
    # Ingressos
    path('ingressos/', views.IngressoListCreateView.as_view(), name='ingresso-list'),
    path('ingressos/<int:pk>/', views.IngressoDetailView.as_view(), name='ingresso-detail'),
    path('meus-ingressos/', views.MeusIngressosView.as_view(), name='meus-ingressos'),
    
    # Notificações
    path('notificacoes/', views.NotificacaoListCreateView.as_view(), name='notificacao-list'),
    path('notificacoes/<int:pk>/', views.NotificacaoDetailView.as_view(), name='notificacao-detail'),
    
    path('', views.api_root, name='api-root'),
]