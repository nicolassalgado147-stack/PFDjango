from django.db import models

class Matricula(models.Model):
    codigo = models.CharField(max_length=20)
