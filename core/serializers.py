from rest_framework import serializers
from django.contrib.auth.models import User
from .models import Evento, Cliente, Ingresso, Notificacao

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'first_name', 'last_name', 'password']
        extra_kwargs = {
            'password': {'write_only': True}
        }

    def create(self, validated_data):
        user = User.objects.create_user(
            username=validated_data['username'],
            email=validated_data.get('email', ''),
            password=validated_data['password'],
            first_name=validated_data.get('first_name', ''),
            last_name=validated_data.get('last_name', '')
        )
        return user

class ClienteSerializer(serializers.ModelSerializer):
    usuario = UserSerializer()
    
    class Meta:
        model = Cliente
        fields = '__all__'

    def create(self, validated_data):
        # Extrai os dados do usuário
        usuario_data = validated_data.pop('usuario')
        
        # Cria o usuário primeiro
        user_serializer = UserSerializer(data=usuario_data)
        user_serializer.is_valid(raise_exception=True)
        usuario = user_serializer.save()
        
        # Cria o cliente vinculado ao usuário
        cliente = Cliente.objects.create(usuario=usuario, **validated_data)
        return cliente

    def update(self, instance, validated_data):
        # Atualiza dados do usuário se fornecidos
        usuario_data = validated_data.pop('usuario', None)
        if usuario_data:
            user_serializer = UserSerializer(instance.usuario, data=usuario_data, partial=True)
            user_serializer.is_valid(raise_exception=True)
            user_serializer.save()
        
        # Atualiza dados do cliente
        for attr, value in validated_data.items():
            setattr(instance, attr, value)
        instance.save()
        
        return instance

class EventoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Evento
        fields = '__all__'

class IngressoSerializer(serializers.ModelSerializer):
    evento = EventoSerializer(read_only=True)
    cliente = ClienteSerializer(read_only=True)
    
    evento_id = serializers.PrimaryKeyRelatedField(
        queryset=Evento.objects.all(), 
        source='evento', 
        write_only=True
    )
    
    class Meta:
        model = Ingresso
        fields = '__all__'
        extra_kwargs = {
            'cliente': {'read_only': True}  # Cliente será definido automaticamente
            }

class NotificacaoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Notificacao
        fields = '__all__'