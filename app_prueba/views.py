from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Registro
from .forms import RegistroForm, BusquedaRegistroForm

@login_required
def lista_registros(request):
    registros = Registro.objects.filter(usuario=request.user)
    form = BusquedaRegistroForm(request.GET)

    if form.is_valid():
        texto = form.cleaned_data.get('texto')
        desde = form.cleaned_data.get('fecha_desde')
        hasta = form.cleaned_data.get('fecha_hasta')
        no_completados = form.cleaned_data.get('no_completados')

        if texto:
            registros = registros.filter(nombre__icontains=texto)
        if desde:
            registros = registros.filter(fecha_inicio__gte=desde)
        if hasta:
            registros = registros.filter(fecha_inicio__lte=hasta)
        if no_completados:
            registros = registros.filter(completado=False)

    return render(request, 'app_prueba/lista.html', {'registros': registros, 'form': form})


@login_required
def crear_registro(request):
    if request.method == 'POST':
        form = RegistroForm(request.POST)
        if form.is_valid():
            registro = form.save(commit=False)
            registro.usuario = request.user
            registro.save()
            return redirect('lista_registros')
    else:
        form = RegistroForm()
    return render(request, 'app_prueba/formulario.html', {'form': form, 'titulo': 'Crear Registro'})


@login_required
def editar_registro(request, id):
    registro = get_object_or_404(Registro, id=id, usuario=request.user)
    if request.method == 'POST':
        form = RegistroForm(request.POST, instance=registro)
        if form.is_valid():
            form.save()
            return redirect('lista_registros')
    else:
        form = RegistroForm(instance=registro)
    return render(request, 'app_prueba/formulario.html', {'form': form, 'titulo': 'Editar Registro'})


@login_required
def eliminar_registro(request, id):
    registro = get_object_or_404(Registro, id=id, usuario=request.user)
    if request.method == 'POST':
        registro.delete()
        return redirect('lista_registros')
    return render(request, 'app_prueba/confirmar_borrado.html', {'registro': registro})