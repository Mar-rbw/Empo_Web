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
# from django.contrib.auth import views as auth_views
from EmpoApp import views as EmpoApp

## https://developer.mozilla.org/es/docs/Learn_web_development/Extensions/Server-side/Django/Authentication
## https://developer.mozilla.org/es/docs/Learn_web_development/Extensions/Server-side/Django/Authentication#creación_de_usuarios_y_grupos
## https://learndjango.com/tutorials/django-login-and-logout-tutorial
## lazy

urlpatterns = [
    # Urls para pruebas de concepto
    path('playground/', EmpoApp.playground, name="playground"),
    
    path('admin/', admin.site.urls),
#    path('login/', auth_views.LoginView.as_view(template_name='login.html'), name='login'),
#    path('logout/', auth_views.LogoutView.as_view(next_page='home'), name='logout'),
#    path('password_change/', auth_views.PasswordChangeView, name='password_change'),
#    path('password_change/done/', auth_views.PasswordChangeDoneView, name='password_change_done'),
#    path('password_reset', auth_views.PasswordResetView, name='password_reset'),
#    path('password_reset/done/', auth_views.PasswordResetDoneView, name='password_reset_done'),
#    path('password_reset/<uidb64>/<token>/', auth_views.PasswordResetConfirmView, name='password_reset_done'),
#    path('reset/done/', auth_views.PasswordResetCompleteView, name='password_reset_complete'),
    path('', EmpoApp.home, name='home'),
    path('producto/listado/', EmpoApp.listado_producto, name='listado_producto'),
    path('producto/detalle/', EmpoApp.detalle_producto, name='detalle_producto'),
    path('carritoCompra/', EmpoApp.carrito_compra, name='carrito_compra'),
    path('user/dashboard', EmpoApp.carrito_compra, name='dashboard_vendedor'),
]
