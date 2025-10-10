from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth import logout
from django.contrib.auth.views import LoginView
from django.urls import reverse_lazy
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.contrib.auth.models import User

from .models import Articulo, Estudiante, EstudianteAutorizador
from .forms import EstudianteForm, UsuarioForm


# ---------- LOGIN / LOGOUT ----------
class CustomLoginView(LoginView):
    template_name = 'revista/login.html'
    redirect_authenticated_user = True

    def get_success_url(self):
        return reverse_lazy('home')


def custom_logout(request):
    logout(request)
    return redirect('home')


# ---------- PÁGINA PRINCIPAL ----------
def home(request):
    articulos = Articulo.objects.filter(autorizado=True).order_by('-fecha_publicacion')[:5]
    es_autorizador = False
    if request.user.is_authenticated:
        es_autorizador = EstudianteAutorizador.objects.filter(usuario=request.user).exists()
    return render(request, 'revista/home.html', {
        'articulos': articulos,
        'es_autorizador': es_autorizador
    })


# ---------- ESTUDIANTES ----------
def lista_estudiantes(request):
    estudiantes = Estudiante.objects.all()
    return render(request, 'revista/lista_estudiantes.html', {'estudiantes': estudiantes})


def crear_estudiante(request):
    if request.method == 'POST':
        form = EstudianteForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Estudiante agregado correctamente.")
            return redirect('lista_estudiantes')
    else:
        form = EstudianteForm()
    return render(request, 'revista/crear_estudiante.html', {'form': form})


# ---------- ARTÍCULOS ----------
def lista_articulos(request):
    articulos = Articulo.objects.filter(autorizado=True).order_by('-fecha_publicacion')
    return render(request, 'revista/articulos.html', {'articulos': articulos})


def detalle_articulo(request, articulo_id):
    articulo = get_object_or_404(Articulo, id=articulo_id)
    return render(request, 'revista/detalle_articulo.html', {'articulo': articulo})


@login_required
def editar_articulo(request, articulo_id):
    articulo = get_object_or_404(Articulo, id=articulo_id)
    if request.method == 'POST':
        articulo.titulo = request.POST.get('titulo')
        articulo.contenido = request.POST.get('contenido')
        articulo.save()
        messages.success(request, 'Artículo actualizado correctamente.')
        return redirect('detalle_articulo', articulo_id=articulo.id)
    return render(request, 'revista/editar_articulo.html', {'articulo': articulo})


def crear_articulo(request):
    if request.method == 'POST':
        titulo = request.POST.get('titulo')
        contenido = request.POST.get('contenido')
        autor = request.user if request.user.is_authenticated else None
        if titulo and contenido:
            Articulo.objects.create(titulo=titulo, contenido=contenido, autor=autor)
            messages.success(request, "Artículo creado y pendiente de revisión.")
            return redirect('lista_articulos')
        else:
            messages.error(request, "Todos los campos son obligatorios.")
    return render(request, 'revista/crear_articulo.html')


@login_required
def revisar_articulos(request):
    if not EstudianteAutorizador.objects.filter(usuario=request.user).exists():
        messages.error(request, "No tienes permisos para revisar artículos.")
        return redirect('home')

    articulos = Articulo.objects.filter(autorizado=False)

    if request.method == 'POST':
        articulo_id = request.POST.get('articulo_id')
        accion = request.POST.get('accion')
        articulo = get_object_or_404(Articulo, id=articulo_id)
        if accion == 'aprobar':
            articulo.autorizado = True
            articulo.save()
            messages.success(request, f'Artículo "{articulo.titulo}" aprobado.')
        elif accion == 'rechazar':
            articulo.delete()
            messages.error(request, f'Artículo "{articulo.titulo}" rechazado.')
        return redirect('revisar_articulos')

    return render(request, 'revista/revisar_articulos.html', {'articulos': articulos})


# ---------- USUARIOS ----------
@login_required
def lista_usuarios(request):
    usuarios = User.objects.all()
    return render(request, 'revista/usuarios/lista_usuarios.html', {'usuarios': usuarios})


@login_required
def crear_usuario(request):
    if request.method == 'POST':
        form = UsuarioForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            password = form.cleaned_data.get('password')
            if password:
                user.set_password(password)
            user.save()
            messages.success(request, f"Usuario '{user.username}' creado correctamente.")
            return redirect('lista_usuarios')
    else:
        form = UsuarioForm()
    return render(request, 'revista/usuarios/crear_usuario.html', {'form': form})


@login_required
def editar_usuario(request, user_id):
    usuario = get_object_or_404(User, id=user_id)

    if request.method == 'POST':
        accion = request.POST.get('accion')

        if accion == 'eliminar':
            if usuario != request.user:  # Evitar que el usuario se elimine a sí mismo
                usuario.delete()
                messages.success(request, f"Usuario '{usuario.username}' eliminado correctamente.")
                return redirect('lista_usuarios')
            else:
                messages.error(request, "No puedes eliminar tu propio usuario.")
                return redirect('editar_usuario', user_id=usuario.id)

        # Si la acción es actualizar
        form = UsuarioForm(request.POST, instance=usuario)
        if form.is_valid():
            user = form.save(commit=False)
            password = form.cleaned_data.get('password')
            if password:
                user.set_password(password)
            user.save()
            messages.success(request, f"Usuario '{user.username}' actualizado correctamente.")
            return redirect('lista_usuarios')
    else:
        form = UsuarioForm(instance=usuario)

    return render(request, 'revista/usuarios/editar_usuario.html', {'form': form, 'usuario': usuario})


# ---------- AUTORIZADORES ----------
def lista_autorizadores(request):
    autorizadores = EstudianteAutorizador.objects.all()
    return render(request, 'revista/autorizadores.html', {'autorizadores': autorizadores})


# ---------- ACERCA ----------
def acerca(request):
    return render(request, 'revista/acerca.html')