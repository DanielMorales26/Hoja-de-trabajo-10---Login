from django import forms
from django.contrib.auth.models import User
from .models import Estudiante, Articulo, Comentario

class ArticuloForm(forms.ModelForm):
    class Meta:
        model = Articulo
        fields = ['titulo', 'contenido', 'autor']


class EstudianteForm(forms.ModelForm):
    class Meta:
        model = Estudiante
        fields = ['nombre', 'correo', 'carrera']


class ComentarioForm(forms.ModelForm):
    class Meta:
        model = Comentario
        fields = ['estudiante', 'texto']


class UsuarioForm(forms.ModelForm):
    password = forms.CharField(widget=forms.PasswordInput, required=False)

    class Meta:
        model = User
        fields = ['username', 'first_name', 'last_name', 'email', 'password']
