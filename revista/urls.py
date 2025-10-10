from django.urls import path
from . import views

urlpatterns = [
    # Página principal
    path('', views.home, name='home'),

    # ---------- ARTÍCULOS ----------
    path('articulos/', views.lista_articulos, name='lista_articulos'),
    path('articulos/<int:articulo_id>/', views.detalle_articulo, name='detalle_articulo'),
    path('articulos/<int:articulo_id>/editar/', views.editar_articulo, name='editar_articulo'),
    path('articulos/crear/', views.crear_articulo, name='crear_articulo'),
    path('articulos/revisar/', views.revisar_articulos, name='revisar_articulos'),

    # ---------- ESTUDIANTES ----------
    path('estudiantes/', views.lista_estudiantes, name='lista_estudiantes'),
    path('estudiantes/crear/', views.crear_estudiante, name='crear_estudiante'),

    # ---------- USUARIOS ----------
    path('usuarios/', views.lista_usuarios, name='lista_usuarios'),              # Listar usuarios
    path('usuarios/crear/', views.crear_usuario, name='crear_usuario'),          # Crear usuario
    path('usuarios/<int:user_id>/editar/', views.editar_usuario, name='editar_usuario'),  # Editar usuario

    # ---------- AUTORIZADORES ----------
    path('autorizadores/', views.lista_autorizadores, name='autorizadores'),

    # ---------- LOGIN / LOGOUT ----------
    path('login/', views.CustomLoginView.as_view(), name='login'),
    path('logout/', views.custom_logout, name='logout'),

    # ---------- ACERCA ----------
    path('acerca/', views.acerca, name='acerca'),
]