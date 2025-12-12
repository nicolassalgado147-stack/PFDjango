from django import forms
from .models import Estudiante

class EstudianteForm(forms.ModelForm):
    class Meta:
        model = Estudiante
        fields = ["nombre", "email", "fecha_nacimiento", "matricula"]

from django import forms

class EmailForm(forms.Form):
    correo = forms.EmailField(label="Correo destino", required=True)

from django import forms

class EnviarCorreoForm(forms.Form):
    email = forms.EmailField(label="Correo destino")


