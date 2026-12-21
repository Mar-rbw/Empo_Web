"""
URL configuration for EmpoProject project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from django.contrib.auth import views as auth_views
from EmpoApp import views as EmpoApp
from EmpoApp.form import (LoginForm, RecuperarPasswordForm,
                          NuevaPasswordForm)
from django.conf import settings
from django.conf.urls.static import static

## https://developer.mozilla.org/es/docs/Learn_web_development/Extensions/Server-side/Django/Authentication
## https://developer.mozilla.org/es/docs/Learn_web_development/Extensions/Server-side/Django/Authentication#creación_de_usuarios_y_grupos
## https://learndjango.com/tutorials/django-login-and-logout-tutorial
## lazy

handler403 = "EmpoApp.views.error_403"
handler404 = "EmpoApp.views.error_404"
handler500 = "EmpoApp.views.error_500"

urlpatterns = [
    # Urls para pruebas de concepto
    path('playground/', EmpoApp.playground, name="playground"),
    
    path('admin/', admin.site.urls),
    path('signin/', EmpoApp.registrar, name='signin'),
    path('login/', auth_views.LoginView.as_view(template_name='login.html', authentication_form=LoginForm), name='login'),
    path('logout/confirmar/', auth_views.LogoutView.as_view(template_name="logout.html"), name='logout_confirmar'),
    path('logout/', auth_views.LogoutView.as_view(next_page='home'), name='logout'),
    path('password_change/', auth_views.PasswordChangeView.as_view(), name='password_change'),
    path('password_change/done/', auth_views.PasswordChangeDoneView.as_view(), name='password_change_done'),
    path('password_reset', auth_views.PasswordResetView.as_view(form_class=RecuperarPasswordForm), name='password_reset'),
    path('password_reset/done/', auth_views.PasswordResetDoneView.as_view(), name='password_reset_done'),
    path('password_reset/<uidb64>/<token>/', auth_views.PasswordResetConfirmView.as_view(form_class=NuevaPasswordForm), name='password_reset_done'),
    path('reset/done/', auth_views.PasswordResetCompleteView.as_view(), name='password_reset_complete'),
    path('', EmpoApp.home, name='home'),
    path('producto/listado/', EmpoApp.listado_producto, name='listado_producto'),
    path('producto/detalle/', EmpoApp.detalle_producto, name='detalle_producto'),
    path('carritoCompra/', EmpoApp.carrito_compra, name='carrito_compra'),
    path('user/dashboard/vendedor/', EmpoApp.dashboard_vendedor, name='dashboard_vendedor'),
    path('user/dashboard/comprador/', EmpoApp.dashboard_comprador, name='dashboard_comprador'),
    path("solicitudes/<int:solicitud_id>/responder/", EmpoApp.responder_solicitud_view, name="responder_solicitud"),
    path("etiquetas/", EmpoApp.lista_etiqueta, name="lista_etiqueta"),
    path("etiquetas/crear/", EmpoApp.crear_etiqueta, name="crear_etiqueta"),
    path("vendedor/productos/", EmpoApp.lista_producto_vendedor, name="lista_producto_vendedor"),
    path("vendedor/productos/crear/", EmpoApp.crear_producto, name="crear_producto"),
    path("vendedor/productos/<int:producto_id>/modificar/", EmpoApp.modificar_producto, name="modificar_producto"),
    path("vendedor/productos/<int:producto_id>/desactivar/",EmpoApp.borrar_producto, name="borrar_producto"),
    path("compras/solicitudes/", EmpoApp.lista_solicitudes_comprador, name="lista_solicitudes_comprador"),
    path("vendedor/solicitudes/", EmpoApp.lista_solicitudes_vendedor, name="lista_solicitudes_vendedor"),
    path("compras/ordenes/", EmpoApp.lista_ordenes_compra, name="lista_ordenes_compra"),
    path("compras/ordenes/crear/", EmpoApp.crear_nueva_orden, name="crear_nueva_orden"),
    path("compras/ordenes/<int:orden_id>/crear-pago/",EmpoApp.crear_nueva_orden,name="crear_nueva_orden"),
    path("vendedor/productos/<int:producto_id>/etiquetas/", EmpoApp.asignar_etiquetas_producto, name="asignar_etiquetas_producto"),
    path("carrito/solicitar/", EmpoApp.enviar_solicitudes, name="enviar_solicitudes"),
    path("ordenes/crear/", EmpoApp.crear_orden_inicial, name="crear_orden_inicial"),
    path("ordenes/<int:orden_id>/pagar/", EmpoApp.pagar_orden, name="pagar_orden"),
    path("solicitudes/<int:solicitud_id>/cancelar/", EmpoApp.cancelar_solicitud, name="cancelar_solicitud"),
    path("perfil/editar/", EmpoApp.editar_perfil, name="editar_perfil"),
    path("categorias/crear/", EmpoApp.crear_categoria, name="crear_categoria"),
    path("vendedor/productos/<int:producto_id>/etiquetas/<int:etiqueta_id>/quitar/", EmpoApp.quitar_etiqueta_producto, name="quitar_etiqueta_producto"
),
] + static(settings.MEDIA_URL,
           document_root=settings.MEDIA_ROOT)
