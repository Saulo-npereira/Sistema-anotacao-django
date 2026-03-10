from django.db import models
from django.contrib.auth.models import User

class Anotacao(models.Model):
    titulo = models.CharField(max_length=100)
    descricao = models.CharField(max_length=255)
    data = models.DateTimeField(auto_now_add=True)
    usuario = models.ForeignKey(User, on_delete=models.CASCADE, related_name='anotacoes', null=True)


    def __str__(self):
        return self.titulo

# Create your models here.
