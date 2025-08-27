from django.urls import path
from . import views

urlpatterns = [
    path('', views.inicio, name='home'),
    path('nosotros/',views.nosotros, name='nosotros'),
    path('contacto/',views.contacto, name='contacto'),
    path('precios/',views.precios, name='precios'),
    path('login/', views.login_view, name='login'),

    # Dashboards
    path('estudiantes/', views.dashboard_estudiantes, name='dashboard_estudiantes'),
    path('profesores/', views.dashboard_profesores, name='dashboard_profesores'),
    path('directivos/', views.dashboard_directivos, name='dashboard_directivos'),
    path('acudientes/', views.dashboard_acudientes, name='dashboard_acudientes'),

    #Directivos
    path('directivos/',views.dashboard_directivos, name='dashboard_directivo'),
    path('dirrectivos/notificaciones/',views.notificaciones_directivos, name='notificaciones_directivos'),
    path('dirrectivos/periodo/',views.periodo_crear_directivos, name='periodo_directivos'),

    #Directivos Usuarios:
    path('usuario/crear/', views.crear_usuario, name='crear_usuario'),
    path('usuario/', views.lista_usuarios, name='lista_usuarios'),
    path('usuario/editar/<int:id>/', views.editar_usuario, name='editar_usuario'),
    path('usuarios/<int:usuario_id>/crear-estudiante/', views.crear_estudiante, name='crear_estudiante'),
    path('usuarios/<int:usuario_id>/crear-directivo/', views.crear_directivo, name='crear_directivo'),
    path('usuarios/<int:usuario_id>/crear-acudiente/', views.crear_acudiente, name='crear_acudiente'),
    path('usuario/eliminar/<int:id>/', views.eliminar_usuario, name='eliminar_usuario'),

    #Directivos Matricula
    path('matricula/', views.lista_matriculas, name='lista_matriculas'),
    path('matricula/crear/', views.crear_matricula, name='crear_matricula'),
    path('matricula/eliminar/<int:pk>/', views.eliminar_matricula, name='eliminar_matricula'),
    path('matricula/editar/<int:pk>/', views.editar_matricula, name='editar_matricula'),

#Direcitvos Curso
    path('curso/', views.crear_curso, name='crear_curso'),
    path('curso/lista/', views.lista_cursos, name='lista_cursos'),
    path('curso/editar/<int:id>/', views.editar_curso, name='editar_curso'),
    path('curso/eliminar/<int:id>/', views.eliminar_curso, name='eliminar_curso'),

#Directivos Materia
    path('materia/', views.crear_materia, name='crear_materia'),
    path('materia/lista/', views.lista_materias, name='lista_materias'),
    path('materia/editar/<int:id>/', views.editar_materia, name='editar_materia'),
    path('materia/eliminar/<int:id>/', views.eliminar_materia, name='eliminar_materia'),

    # Acudientes
    path('acudientes/actividades/', views.actividades_acudientes, name='actividades_acudientes'),
    path('acudientes/asistencia/', views.asistencia_acudientes, name='asistencia_acudientes'),
    path('acudientes/notificaciones/', views.notificaciones_acudientes, name='notificaciones_acudientes'),
    path('acudientes/editar_perfil/', views.editar_perfil_acudientes, name='editar_perfil_acudientes'),
    path('acudientes/actualizar_perfil/', views.actualizar_perfil_acudientes, name='actualizar_perfil_acudientes'),

]
