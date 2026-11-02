from django import forms
from django.contrib.auth.models import User

from django.contrib.auth.forms import (
    UserCreationForm,
    AuthenticationForm,
    PasswordResetForm,
    SetPasswordForm
)

from .models import (
    PerfilUsuario,
    Producto,
    Etiqueta,
    Categoria
)


class PerfilUsuarioForm(forms.ModelForm):

    class Meta:
        model = PerfilUsuario
        fields = [
            "rut",
            "celular",
            "direccion",
            "telefono_fijo",
            "pais",
            "ciudad",
            "region",
            "codigo_postal",
        ]


class EtiquetaForm(forms.ModelForm):

    class Meta:
        model = Etiqueta
        fields = ["nombre"]


class ProductoForm(forms.ModelForm):

    class Meta:
        model = Producto
        fields = [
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
        fields = ["nombre"]


class RegistroForm(UserCreationForm):

    first_name = forms.CharField(label="Nombre")
    last_name = forms.CharField(label="Apellido")
    email = forms.EmailField(label="Correo electrónico")

    class Meta(UserCreationForm.Meta):
        model = User
        fields = (
            "username",
            "first_name",
            "last_name",
            "email",
        )


class LoginForm(AuthenticationForm):

    username = forms.EmailField(
        label="Correo electrónico"
    )


class RecuperarPasswordForm(PasswordResetForm):
    pass


class NuevaPasswordForm(SetPasswordForm):
    pass