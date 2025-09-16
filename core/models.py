from django.db import models
from django.contrib.auth.models import User

class Evento(models.Model):
    nome = models.CharField(max_length=200)
    descricao = models.TextField()
    data = models.DateTimeField()
    local = models.CharField(max_length=200)
    capacidade = models.IntegerField()
    preco_base = models.DecimalField(max_digits=10, decimal_places=2)
    criado_em = models.DateTimeField(auto_now_add=True)
    atualizado_em = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.nome

    class Meta:
        ordering = ['-data']

class Cliente(models.Model):
    usuario = models.OneToOneField(User, on_delete=models.CASCADE)
    cpf = models.CharField(max_length=11, unique=True)
    telefone = models.CharField(max_length=15)
    data_nascimento = models.DateField()
    criado_em = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.usuario.first_name} {self.usuario.last_name}"

class Ingresso(models.Model):
    TIPOS_INGRESSO = [
        ('inteira', 'Inteira'),
        ('meia', 'Meia'),
        ('promocional', 'Promocional'),
    ]

    evento = models.ForeignKey(Evento, on_delete=models.CASCADE, related_name='ingressos')
    cliente = models.ForeignKey(Cliente, on_delete=models.CASCADE, related_name='ingressos')
    tipo = models.CharField(max_length=20, choices=TIPOS_INGRESSO)
    preco_pago = models.DecimalField(max_digits=10, decimal_places=2)
    codigo = models.CharField(max_length=20, unique=True)
    utilizado = models.BooleanField(default=False)
    comprado_em = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Ingresso {self.codigo} - {self.evento.nome}"

    class Meta:
        ordering = ['-comprado_em']

class Notificacao(models.Model):
    TIPOS_NOTIFICACAO = [
        ('email', 'Email'),
        ('sms', 'SMS'),
        ('push', 'Push Notification'),
    ]

    cliente = models.ForeignKey(Cliente, on_delete=models.CASCADE, related_name='notificacoes')
    tipo = models.CharField(max_length=20, choices=TIPOS_NOTIFICACAO)
    titulo = models.CharField(max_length=200)
    mensagem = models.TextField()
    lida = models.BooleanField(default=False)
    enviada_em = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Notificação para {self.cliente} - {self.titulo}"

    class Meta:
        ordering = ['-enviada_em']