from django import forms
from django.contrib.auth.models import User

from django.contrib.auth.forms import (
    UserCreationForm,
    AuthenticationForm,
    PasswordResetForm,
    SetPasswordForm
)

from .models import PerfilUsuario

from .models import (
    PerfilUsuario,
    Producto,
    Etiqueta,
    Categoria,
    MetodoPago,
    PasarelaPago,
    Solicitud,
    DetalleOrden,
    OrdenCompra
)

class BootstrapFormMixin:
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        for field in self.fields.values():
            widget = field.widget

            if widget.is_hidden:
                continue

            if isinstance(widget, (forms.CheckboxInput, forms.CheckboxSelectMultiple)):
                css_class = "form-check-input"
            elif isinstance(widget, forms.Select):
                css_class = "form-select"
            else:
                css_class = "form-control"

            existentes = widget.attrs.get("class", "")
            widget.attrs["class"] = (
                f"{existentes} {css_class}".strip()
            )


from django import forms


class DetallesParaOrdenField(forms.ModelMultipleChoiceField):
    def label_from_instance(self, detalle):
        return (
            f"{detalle.nombre_producto} — "
            f"{detalle.cantidad} unidades — "
            f"${detalle.subtotal} CLP"
        )


class NuevaOrdenForm(BootstrapFormMixin, forms.Form):
    detalles = DetallesParaOrdenField(
        label="Productos aprobados",
        queryset=DetalleOrden.objects.none(),
        widget=forms.CheckboxSelectMultiple,
    )

    metodo_pago = forms.ModelChoiceField(
        label="Método de pago",
        queryset=MetodoPago.objects.none(),
    )

    pasarela = forms.ModelChoiceField(
        label="Pasarela",
        queryset=PasarelaPago.objects.none(),
    )

    def __init__(
        self,
        *args,
        usuario,
        orden_inicial,
        **kwargs,
    ):
        super().__init__(*args, **kwargs)

        # La vista debe proporcionar una orden inicial válida.
        if (
            orden_inicial.usuario_id != usuario.pk
            or orden_inicial.orden_origen_id is not None
            or orden_inicial.estado == orden_inicial.Estado.CANCELADA
        ):
            raise ValueError(
                "Se requiere una orden inicial válida del usuario."
            )

        self.fields["detalles"].queryset = (
            DetalleOrden.objects
            .filter(
                orden=orden_inicial,
                solicitud__comprador=usuario,
                solicitud__estado=Solicitud.Estado.ACEPTADA,
                detalle_origen__isnull=True,
            )
            .exclude(estado__in=[DetalleOrden.Estado.CANCELADO, DetalleOrden.Estado.REEMBOLSADO])
            .exclude(detalles_pago__orden__estado__in=[
                OrdenCompra.Estado.PENDIENTE_PAGO,
                OrdenCompra.Estado.PROCESANDO,
                OrdenCompra.Estado.PAGADA,
            ])
            .order_by("pk")
)

        self.fields["metodo_pago"].queryset = (
            MetodoPago.objects
            .filter(estado=MetodoPago.Estado.ACTIVO)
            .order_by("proveedor", "tipo")
        )

        self.fields["pasarela"].queryset = (
            PasarelaPago.objects
            .filter(estado=PasarelaPago.Estado.OPERATIVA)
            .order_by("proveedor")
        )
        

class AgregarCarritoForm(BootstrapFormMixin, forms.Form):
    cantidad = forms.IntegerField(
        label="Cantidad",
        min_value=1,
        initial=1,
        widget=forms.NumberInput(attrs={
            "class": "form-control text-center",
            "step": 1,
        }),
    )

    def __init__(self, *args, stock, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields["cantidad"].max_value = stock
        self.fields["cantidad"].widget.attrs["max"] = stock

    def clean_cantidad(self):
        cantidad = self.cleaned_data["cantidad"]
        maximo = self.fields["cantidad"].max_value

        if cantidad > maximo:
            raise forms.ValidationError(
                "La cantidad supera el stock disponible."
            )

        return cantidad


class PerfilUsuarioForm(BootstrapFormMixin, forms.ModelForm):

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
            "rutaImagen"
        ]
        
        labels = {
            "rut": "RUT",
            "celular": "Celular",
            "direccion" : "Dirección",
            "telefono_fijo": "Teléfono fijo",
            "pais": "País",
            "ciudad": "Ciudad",
            "region": "Región",
            "codigo_postal" : "Código postal",
            "rutaImagen": "Imagén de Perfil"
        }
        
        help_texts = {
            "rut": "Ejemplo: 12.345.678-5",
            "telefono_fijo": "Obligatorio para vendedores",
            "celular": "Ej: +56912345678",
            "direccion" : "Ej: Ejemplo #1234",
            "pais": "Ingrese su país",
            "ciudad": "Ingrese su ciudad",
            "region": "Ingrese su Región",
            "codigo_postal" : "Ingrese su Código postal",
            "rutaImagen": "Opcional. JPEG o PNG, máximo 2 MB."
        }
        
        widgets = {
            "celular": forms.TextInput(attrs={"type": "tel", "autocomplete": "tel"}),
            "telefono_fijo": forms.TextInput(attrs={"type": "tel"}),
            "direccion": forms.TextInput(attrs={
                "autocomplete": "street-address",
            }),
            "ciudad": forms.TextInput(attrs={
                "autocomplete": "address-level2",
            }),
            "region": forms.TextInput(attrs={
                "autocomplete": "address-level1",
            }),
            "codigo_postal": forms.TextInput(attrs={
                "autocomplete": "postal-code",
            }),
            "rutaImagen": forms.ClearableFileInput(attrs={
                "accept": "image/jpeg,image/png",
            }),
        }

from django import forms

from .models import Etiqueta


class EtiquetaForm(BootstrapFormMixin, forms.ModelForm):
    class Meta:
        model = Etiqueta
        fields = ["nombre"]

        labels = {
            "nombre": "Nombre de la etiqueta",
        }

        help_texts = {
            "nombre": "Ejemplo: Nuevo, Oferta o Artesanal.",
        }

        widgets = {
            "nombre": forms.TextInput(attrs={
                "placeholder": "Ingrese una etiqueta",
                "maxlength": 100,
            }),
        }

    def clean_nombre(self):
        nombre = " ".join(self.cleaned_data["nombre"].split())

        coincidencias = Etiqueta.objects.filter(
            nombre__iexact=nombre,
        )

        if self.instance.pk:
            coincidencias = coincidencias.exclude(
                pk=self.instance.pk,
            )

        if coincidencias.exists():
            raise forms.ValidationError(
                "Ya existe una etiqueta con ese nombre."
            )

        return nombre


class AsignarEtiquetasForm(BootstrapFormMixin, forms.Form):
    etiquetas = forms.ModelMultipleChoiceField(
        label="Etiquetas para agregar",
        queryset=Etiqueta.objects.order_by("nombre"),
        widget=forms.CheckboxSelectMultiple,
        help_text="Cada producto admite como máximo cinco etiquetas.",
    )

    def clean_etiquetas(self):
        etiquetas = self.cleaned_data["etiquetas"]

        if len(etiquetas) > 5:
            raise forms.ValidationError(
                "Selecciona como máximo cinco etiquetas."
            )

        return etiquetas
            
class ProductoForm(BootstrapFormMixin, forms.ModelForm):

    class Meta:
        model = Producto
        fields = [
            "nombre",
            "descripcion",
            "categoria",
            "precio",
            "stock",
            "rutaImagen",
            "estado"
        ]

        labels = {
            "categoria": "Categoría",
            "nombre": "Nombre",
            "descripcion": "Descripción",
            "precio": "Precio en CLP",
            "stock": "Stock",
            "rutaImagen": "Imagen del producto",
            "estado": "Estado"
        }

        help_texts = {
            "precio": "Ingrese un monto entero mayor que cero.",
            "rutaImagen": "JPEG o PNG, máximo 2 MiB.",
            "categoria": "Seleccione la categoria",
            "nombre": "Ingrese el nombre del producto",
            "descripcion": "Describa su producto",
            "stock": "Ingrese el stock DISPONIBLE del producto",
            "estado": "Seleccione si esta Activo/Agotado/Inactivo"
        }

        widgets = {
            "descripcion": forms.Textarea(attrs={
                "rows": 4,
                "maxlength": 500,
            }),
            "rutaImagen": forms.ClearableFileInput(attrs={
                "accept": "image/jpeg,image/png",
            }),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields["precio"].min_value = 1
        self.fields["stock"].min_value = 0

        self.fields["precio"].widget.attrs.update({
            "min": 1,
            "step": 1,
        })

        self.fields["stock"].widget.attrs.update({
            "min": 0,
            "step": 1,
        })

    def clean_precio(self):
        precio = self.cleaned_data["precio"]

        if precio <= 0:
            raise forms.ValidationError(
                "El precio debe ser mayor que cero."
            )

        return precio


class CategoriaForm(BootstrapFormMixin, forms.ModelForm):
    class Meta:
        model = Categoria
        fields = ["nombre"]
        labels = {"nombre": "Nombre"}
        help_texts = {"nombre": "Ingrese nueva categoría"}

    def clean_nombre(self):
        nombre = " ".join(self.cleaned_data["nombre"].split())
        if Categoria.objects.filter(nombre__iexact=nombre).exclude(pk=self.instance.pk).exists():
            raise forms.ValidationError("Ya existe una categoría con ese nombre.")
        return nombre

class RegistroForm(BootstrapFormMixin, UserCreationForm):

    first_name = forms.CharField(
        label="Nombre",
        max_length=150,
        widget=forms.TextInput(attrs={
            "autocomplete": "given-name",
            })
        )
    last_name = forms.CharField(
        label="Apellido",
        max_length=150,
        widget=forms.TextInput(attrs={
            "autocomplete": "family-name"
        })
    )
    email = forms.EmailField(
        label="Correo electrónico",
        max_length=254,
        widget=forms.TextInput(attrs={
            "autocomplete": "email"
        }))

    class Meta(UserCreationForm.Meta):
        model = User
        fields = (
            "username",
            "first_name",
            "last_name",
            "email",
        )
        
    def clean_email(self):
        email = self.cleaned_data["email"]

        if User.objects.filter(email__iexact=email).exists():
            raise forms.ValidationError("No es posible registrar ese correo electrónico.")
        return email


class LoginForm(AuthenticationForm):
    username = forms.CharField(
        label="Nombre de usuario",
        max_length=150,
        widget=forms.TextInput(attrs={
            "class": "form-control",
            "autocomplete": "username",
            "autofocus": True,
        }),
    )

    password = forms.CharField(
        label="Contraseña",
        strip=False,
        widget=forms.PasswordInput(attrs={
            "class": "form-control",
            "autocomplete": "current-password",
        }),
    )

    def confirm_login_allowed(self, user):
        super().confirm_login_allowed(user)

        try:
            perfil = user.perfil
        except PerfilUsuario.DoesNotExist as exc:
            raise forms.ValidationError(
                "No es posible iniciar sesión con esta cuenta.",
                code="acceso_denegado",
            ) from exc

        if perfil.estado != PerfilUsuario.Estado.ACTIVO:
            raise forms.ValidationError(
                "No es posible iniciar sesión con esta cuenta.",
                code="acceso_denegado",
            )


class RecuperarPasswordForm(BootstrapFormMixin, PasswordResetForm):
    pass


class NuevaPasswordForm(BootstrapFormMixin, SetPasswordForm):
    pass


class AccionCarritoForm(forms.Form):
    accion = forms.ChoiceField(choices=[
        ("agregar", "Agregar"),
        ("actualizar", "Actualizar"),
        ("eliminar", "Eliminar"),
    ])

    producto_id = forms.IntegerField(min_value=1)

    cantidad = forms.IntegerField(
        min_value=1,
        required=False,
    )

    def clean(self):
        cleaned_data = super().clean()

        accion = cleaned_data.get("accion")
        cantidad = cleaned_data.get("cantidad")

        if (
            accion in {"agregar", "actualizar"}
            and cantidad is None
            and "cantidad" not in self.errors
        ):
            self.add_error(
                "cantidad",
                "Debes indicar una cantidad.",
            )

        return cleaned_data


class FiltroProductoForm(forms.Form):
    categoria = forms.ModelChoiceField(
        label="Categoría",
        queryset=Categoria.objects.order_by("nombre"),
        required=False,
        empty_label="Todas las categorías",
        widget=forms.Select(attrs={"class": "form-select"}),
    )

    orden = forms.ChoiceField(
        label="Ordenar por",
        required=False,
        choices=[
            ("recientes", "Fecha: nuevo a antiguo"),
            ("antiguos", "Fecha: antiguo a nuevo"),
            ("precio_asc", "Precio: menor a mayor"),
            ("precio_desc", "Precio: mayor a menor"),
        ],
        widget=forms.Select(attrs={"class": "form-select"}),
    )
