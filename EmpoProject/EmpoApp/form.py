from django import forms
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm, PasswordResetForm, SetPasswordForm, 

from .models import PerfilUsuario, Producto, Etiqueta, Categoria

## https://medium.com/@21bcs11201/django-built-in-auth-forms-477bab52d2cb

""" Lo que se heredo de AUTH_USER
    AUTH_USER {
        int id PK
        string username UK
        string password
        string first_name
        string last_name
        string email
        boolean is_staff
        boolean is_active
        boolean is_superuser
        datetime last_login
        datetime date_joined
    } """

class RegistrarUsuario(UserCreationForm)



class PerfilUsuarioForm(forms.ModelForm)):
    class Meta:
        model = PerfilUsuario
        field = [
            "rut",
            "celular",
            "direccion",
            "telefono_fijo",
            "pais",
            "ciudad",
            "region",
            "codigo_postal"
        ]
class ImagenPerfilForm(forms.ModelForm):
    model = PerfilUsuario
    fields = ["rutaImagen"]

class EtiquetaForm(forms.ModelForm):
    class Meta:
        model = Etiqueta
        field = ["nombre"]

class ProductoForm(forms.ModelForm):
    class Meta:
        model = Producto
        field = [
            "categoria",
            "nombre",
            "descripcion",
            "precio",
            "stock",
            "rutaImagen",
            "estado"
            ]

class CategoriaForm(forms.ModelForm):
    class Meta:
        model = Categoria
        field = ["nombre"]