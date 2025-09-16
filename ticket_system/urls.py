from django.contrib import admin
from django.urls import path, include
from rest_framework import routers
from core import views

router = routers.DefaultRouter()
router.register(r'events', views.EventoViewSet, basename='event')
router.register(r'clients', views.ClienteViewSet, basename='client')
router.register(r'tickets', views.IngressoViewSet, basename='ticket')
router.register(r'notifications', views.NotificacaoViewSet, basename='notification')

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include(router.urls)),
    path('api-auth/', include('rest_framework.urls', namespace='rest_framework')),
]