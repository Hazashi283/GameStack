from django.db import models
from django.contrib.auth.models import AbstractUser, BaseUserManager

class Proprietario(models.Model):
    nome = models.CharField(max_length=100)

    def __str__(self):
        return self.nome


class Jogo(models.Model):
    nome = models.CharField(max_length=150)

    def __str__(self):
        return self.nome


class Loja(models.Model):
    nome = models.CharField(max_length=150)
    proprietarios = models.ManyToManyField(Proprietario, related_name="lojas")
    catalogo = models.ManyToManyField(Jogo, related_name="lojas")

    def __str__(self):
        return self.nome