from django.db import models
from django.contrib.auth.models import AbstractUser

class Usuario(AbstractUser):
    # Definimos los roles de usuario
    ROLES = (
        ('visitante', 'Visitante'),
        ('miembro', 'Miembro'),
        ('colaborador', 'Colaborador'),
    )

    imagen = models.ImageField(null=True, blank=True, upload_to='usuario', default='usuario/user-default.png')
    rol = models.CharField(max_length=20, choices=ROLES, default='miembro') # Asignamos el rol por defecto

    def __str__(self):
        return self.username
