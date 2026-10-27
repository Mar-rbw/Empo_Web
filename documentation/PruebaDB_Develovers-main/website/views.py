from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .forms import ProyectoForm, RegistroForm
from .models import Proyecto, Categoria
from django.contrib.auth import login
from django.contrib import messages
from django.db.models import Q
from django.core.exceptions import PermissionDenied

# Create your views here.
def home(request):
    return render(request, 'home.html')

@login_required
def crear_proyecto(request):
    if request.method == 'POST':
        form = ProyectoForm(request.POST)
        if form.is_valid():
            proyecto = form.save(commit=False)
            proyecto.usuario = request.user #asigna al usuario conectado (autenticado)
            proyecto.save()
            form.save_m2m()
            return redirect('lista_proyectos')
    else:
        form = ProyectoForm()
        return render(request, 'crear_proyecto.html', {'form': form})

@login_required
def editar_proyecto(request, pk):
    proyecto = get_object_or_404(Proyecto, pk = pk)
    if proyecto.usuario != request.user:
        raise PermissionDenied
    if request.method == 'POST':
        form = ProyectoForm(request.POST, instance=proyecto)
        if form.is_valid():
            form.save()
            return redirect('lista_proyectos')
    else:
        form = ProyectoForm(instance=proyecto)
    return render(request, 'crear_proyecto.html', { 'form': form })

@login_required
def eliminar_proyecto(request, pk):
    proyecto = get_object_or_404(Proyecto, pk = pk)
    if proyecto.usuario != request.user:
        raise PermissionDenied
    if request.method == 'POST':
        proyecto.delete()
        return redirect('lista_proyectos')
    return render(request, 'eliminar_proyecto.html', { 'proyecto': proyecto })

@login_required
def lista_proyectos(request):
    q = request.GET.get('q', '')
    categoria = request.GET.get('categoria', '')

    proyectos = Proyecto.objects.order_by('titulo') # SELECT * FROM proyecto

    if q:
        proyectos = proyectos.filter(
            Q(titulo__icontains=q) | 
            Q(descripcion__icontains=q)
        ) # SELECT * FROM proyecto WHERE titulo LIKE '%q%' OR descripcion LIKE '%q%'
    if categoria:
        proyectos = proyectos.filter(
            Q(categoria_id=categoria)
        )

    return render(request, 'lista_proyectos.html', { 
        'proyectos': proyectos,
        'q': q,
        'categorias': Categoria.objects.order_by('nombre'),
        'categoria_id': categoria
    })

def registro(request):
    if request.method == 'POST':
        form = RegistroForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, f'Bienvenido, {user.username}.')
            return redirect('home')
    else:
        form = RegistroForm()
    return render(request, 'registro.html', {'form': form})
