from django.db import models
from matricula.models import Matricula

class Estudiante(models.Model):
    nombre = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    fecha_nacimiento = models.DateField()

    matricula = models.OneToOneField(
        Matricula,
        null=True,
        blank=True,
        on_delete=models.CASCADE,
        related_name="estudiante"
    )
