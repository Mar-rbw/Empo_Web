from django.shortcuts import render

# Create your views here.
def playground(request):
    return render(request, "playground.html")

def home(request):
    return render(request, 'home.html')

def listado_producto(request):
    return render(request, 'listadoProducto.html')

def detalle_producto(request):
    return render(request, 'detalleProducto.html')

def carrito_compra(request):
    return render(request, 'carritoCompra.html')

def dashboard(request):
    return render(request, 'dashboard.html')