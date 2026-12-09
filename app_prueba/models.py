from django.db import models
from django.contrib.auth.models import User
from django.core.validators import MinValueValidator, MaxValueValidator

class Registro(models.Model):
    OPCIONES = [
        ('A', 'Opción A'),
        ('B', 'Opción B'),
        ('C', 'Opción C'),
    ]

    nombre = models.CharField(max_length=100, unique=True)
    descripcion = models.TextField(max_length=500)
    categoria = models.CharField(max_length=1, choices=OPCIONES, default='A')
    puntuacion = models.IntegerField(validators=[MinValueValidator(1), MaxValueValidator(5)])
    fecha_inicio = models.DateField()
    fecha_fin = models.DateField()
    completado = models.BooleanField(default=False)
    usuario = models.ForeignKey(User, on_delete=models.CASCADE)

    def __str__(self):
        return self.nombre