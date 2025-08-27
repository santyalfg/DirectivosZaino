from django.shortcuts import render, redirect
from django.views.decorators.csrf import csrf_exempt
from django.http import HttpResponse, JsonResponse
from django.contrib import messages
from django.shortcuts import render, redirect, get_object_or_404
from .models import Usuario, Directivos, Matricula, Curso, Materia
from datetime import date
import json
from .forms import  UsuarioForm, EstudiantesForm, DirectivosForm, AcudienteForm, MatriculaForm, CursoForm, MateriaForm

#Paginas Estaticas:
def inicio(request):
    return render (request, "staticPage/index.html")

def nosotros(request):
    return render (request, "staticPage/nosotros.html")

def contacto(request):
    return render (request, "staticPage/contacto.html")

def precios(request):
    return render (request, "staticPage/precio.html")


#Loggin 
def redirect_to_login(request):
    return redirect('login')


def login_view(request):
    mensaje = ''
    if request.method == 'POST':
        correo = request.POST.get('correo', '').strip()
        contraseña = request.POST.get('contraseña', '').strip()

        try:
            usuario = Usuario.objects.get(correo=correo, Us_contraseña=contraseña)
            
            
            # Guardamos el usuario en sesión
            request.session['usuario_id'] = usuario.Us_id
            request.session['tipo_usuario'] = usuario.TipoUsuario.TusTiposUsuario
            request.session['usuario_nombre'] = usuario.Us_nombre

            # Obtener cargo si es directivo
            try:
                directivo = Directivos.objects.get(Us_id=usuario.Us_id)
                request.session['Dir_cargo'] = directivo.Dir_cargo
            except Directivos.DoesNotExist:
                request.session['Dir_cargo'] = None

            # Redirigir según tipo de usuario
            tipo_id = usuario.TipoUsuario.Tus_id

            if tipo_id == 2:  # estudiante
                return redirect('dashboard_estudiantes')
            elif tipo_id == 1:  # profesor
                return redirect('dashboard_profesores')
            elif tipo_id == 3:  # directivo
                return redirect('dashboard_directivos')
            elif tipo_id == 4:  # acudiente
                return redirect('dashboard_acudientes')
            else:
                mensaje = 'Tipo de usuario no válido'

        except Usuario.DoesNotExist:
            mensaje = 'Correo o contraseña incorrectos'

    return render(request, 'registration/login.html', {'mensaje': mensaje})

def get_usuario_from_session(request):
    usuario_id = request.session.get('usuario_id')
    if usuario_id:
        try:
            return Usuario.objects.get(Us_id=usuario_id)
        except Usuario.DoesNotExist:
            return None
    return None

def get_cargo_directivo(request):
    usuario_id = request.session.get('usuario_id')
    if usuario_id:
        try:
            directivo = Directivos.objects.get(Us_id=usuario_id)  # Buscar el directivo por su usuario
            return directivo.Dir_cargo
        except Directivos.DoesNotExist:
            return None
    return None



@csrf_exempt
def actualizar_perfil_acudientes(request):
    if request.method == 'POST':
        usuario = get_usuario_from_session(request)
        if not usuario:
            return JsonResponse({'error': 'Usuario no autenticado'}, status=403)

        try:
            data = json.loads(request.body.decode('utf-8'))

            usuario.Us_nombre = data.get('username', usuario.Us_nombre)
            usuario.correo = data.get('email', usuario.correo)
            usuario.Us_contraseña = data.get('password', usuario.Us_contraseña)

            # ✅ Solución: asegurarse de que fecha_registro tenga un valor
            if not usuario.fecha_registro:
                usuario.fecha_registro = date.today()

            usuario.save()

            # Actualizamos el nombre en la sesión
            request.session['usuario_nombre'] = usuario.Us_nombre

            return JsonResponse({'success': True})
        except Exception as e:
            return JsonResponse({'error': str(e)}, status=400)

    return JsonResponse({'error': 'Método no permitido'}, status=405)

# Dashboards simples para probar
def dashboard_estudiantes(request):
    return HttpResponse('<h1>Dashboard Estudiantes - Login Exitoso!</h1>')

def dashboard_profesores(request):
    return HttpResponse('<h1>Dashboard Profesores - Login Exitoso!</h1>')
#--------------------------------------------
#Directivos
#----------------------------------------------
def dashboard_directivos(request):
    usuario = get_usuario_from_session(request)
    return render(request, 'directivos/dashboard_directivos.html', {'usuario': usuario})
    

def dashboard_cargo_directivos(request):
    cargo = get_cargo_directivo(request)
    return render(request, 'directivos/dashboard_directivos.html', {'cargo' : cargo})




# ----------------------------
# USUARIO
# ----------------------------

def crear_usuario(request):
    if request.method == 'POST':
        usuario_form = UsuarioForm(request.POST)
        if usuario_form.is_valid():
            usuario = usuario_form.save()
            if str(usuario.TipoUsuario).lower() == 'estudiante':
                return redirect('crear_estudiante', usuario_id=usuario.Us_id)
            elif str(usuario.TipoUsuario).lower() == 'directivo':
                return redirect('crear_directivo', usuario_id=usuario.Us_id)
            elif str(usuario.TipoUsuario).lower() == 'acudiente':
                return redirect('crear_acudiente', usuario_id=usuario.Us_id)
            else:
                messages.success(request, 'Usuario registrado exitosamente.')
                return redirect('lista_usuarios')
    else:
        usuario_form = UsuarioForm()
    return render(request, 'directivos/usuario.html', {'usuario_form': usuario_form})


def lista_usuarios(request):
    usuarios = Usuario.objects.all()
    return render(request, 'directivos/usuario_form.html', {'usuarios': usuarios})


def editar_usuario(request, id):
    usuario = get_object_or_404(Usuario, pk=id)
    if request.method == 'POST':
        form = UsuarioForm(request.POST, instance=usuario)
        if form.is_valid():
            form.save()
            messages.success(request, 'Usuario actualizado correctamente.')
            return redirect('lista_usuarios')
    else:
        form = UsuarioForm(instance=usuario)
    return render(request, 'directivos/editar_usuario.html', {'form': form, 'usuario': usuario})


def eliminar_usuario(request, id):
    usuario = get_object_or_404(Usuario, pk=id)
    if request.method == 'POST':
        usuario.delete()
        messages.success(request, 'Usuario eliminado correctamente.')
        return redirect('lista_usuarios')
    return render(request, 'directivos/eliminar_usuario.html', {'usuario': usuario})

# ----------------------------
# USUARIO + ESTUDIANTE
# ----------------------------


def crear_estudiante(request, usuario_id):
    usuario = get_object_or_404(Usuario, pk=usuario_id)
    if request.method == 'POST':
        estudiante_form = EstudiantesForm(request.POST)
        if estudiante_form.is_valid():
            estudiante = estudiante_form.save(commit=False)
            estudiante.Usuario_us_id = usuario
            estudiante.save()
            messages.success(request, 'Datos del estudiante registrados correctamente.')
            return redirect('lista_usuarios')
    else:
        estudiante_form = EstudiantesForm()
    return render(request, 'directivos/crear_estudiante.html', {'estudiante_form': estudiante_form, 'usuario': usuario})




# ----------------------------
# USUARIO + DIRECTIVOS
# ----------------------------

def crear_directivo(request, usuario_id):
    usuario = get_object_or_404(Usuario, pk=usuario_id)
    if request.method == 'POST':
        directivo_form = DirectivosForm(request.POST)
        if directivo_form.is_valid():
            directivo = directivo_form.save(commit=False)
            directivo.Us_id = usuario
            directivo.save()
            messages.success(request, 'Datos del directivo registrados correctamente.')
            return redirect('lista_usuarios')
    else:
        directivo_form = DirectivosForm()
    return render(request, 'directivos/crear_directivo.html', {'directivo_form': directivo_form, 'usuario': usuario})

# ----------------------------
# USUARIO + ACUDIENTE
# ----------------------------

def crear_acudiente(request, usuario_id):
    usuario = get_object_or_404(Usuario, pk=usuario_id)
    if request.method == 'POST':
        form = AcudienteForm(request.POST)
        if form.is_valid():
            acudiente = form.save(commit=False)
            acudiente.Usuario_Us_id = usuario  
            acudiente.save()
            messages.success(request, 'Datos del acudiente registrados correctamente.')
            return redirect('lista_usuarios')
    else:
        form = AcudienteForm()
    return render(request, 'directivos/crear_acudiente.html', {'form': form, 'usuario': usuario})

# ----------------------------
# MATRICULA 
# ----------------------------

def lista_matriculas(request):
    matriculas = Matricula.objects.all()
    return render(request, 'directivos/matricula_form.html', {'matricula': matriculas})

def crear_matricula(request):
    if request.method == 'POST':
        form = MatriculaForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Matrícula registrada correctamente.')
            return redirect('lista_matriculas')
    else:
        form = MatriculaForm()
    return render(request, 'directivos/matricula.html', {'form': form})

def editar_matricula(request, pk):
    matricula = get_object_or_404(Matricula, pk=pk)
    if request.method == 'POST':
        form = MatriculaForm(request.POST, instance=matricula)
        if form.is_valid():
            form.save()
            messages.success(request, 'Matrícula actualizada correctamente.')
            return redirect('lista_matriculas')
    else:
        form = MatriculaForm(instance=matricula)
    return render(request, 'directivos/editar_matricula.html', {'form': form})

def eliminar_matricula(request, pk):
    matricula = get_object_or_404(Matricula, pk=pk)

    if request.method == 'POST':
        matricula.delete()
        messages.success(request, 'Matrícula eliminada correctamente.')
        return redirect('lista_matriculas')

    return render(request, 'directivos/eliminar_matricula.html', {'matricula': matricula})

# ----------------------------
# CURSO
# ----------------------------

def crear_curso(request):
    if request.method == 'POST':
        form = CursoForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Curso registrado exitosamente.')
            return redirect('lista_cursos')
    else:
        form = CursoForm()
    return render(request, 'directivos/curso.html', {'form': form})


def lista_cursos(request):
    cursos = Curso.objects.all()
    return render(request, 'directivos/curso_form.html', {'cursos': cursos})


def editar_curso(request, id):
    curso = get_object_or_404(Curso, pk=id)
    if request.method == 'POST':
        form = CursoForm(request.POST, instance=curso)
        if form.is_valid():
            form.save()
            messages.success(request, 'Curso actualizado.')
            return redirect('lista_cursos')
    else:
        form = CursoForm(instance=curso)
    return render(request, 'directivos/editar_curso.html', {'form': form})


def eliminar_curso(request, id):
    curso = get_object_or_404(Curso, pk=id)
    if request.method == 'POST':
        curso.delete()
        messages.success(request, 'Curso eliminado correctamente.')
        return redirect('lista_cursos')
    return render(request, 'directivos/eliminar_curso.html', {'curso': curso})


# ----------------------------
# MATERIA
# ----------------------------

def crear_materia(request):
    if request.method == 'POST':
        form = MateriaForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Materia registrada exitosamente.')
            return redirect('lista_materias')
    else:
        form = MateriaForm()
    return render(request, 'directivos/materia.html', {'form': form})


def lista_materias(request):
    materias = Materia.objects.select_related('Curso_Cur_id').all()
    return render(request, 'directivos/materia_form.html', {'materias': materias})


def editar_materia(request, id):
    materia = get_object_or_404(Materia, pk=id)
    if request.method == 'POST':
        form = MateriaForm(request.POST, instance=materia)
        if form.is_valid():
            form.save()
            messages.success(request, 'Materia actualizada.')
            return redirect('lista_materias')
    else:
        form = MateriaForm(instance=materia)
    return render(request, 'directivos/editar_materia.html', {'form': form})


def eliminar_materia(request, id):
    materia = get_object_or_404(Materia, pk=id)
    if request.method == 'POST':
        materia.delete()
        messages.success(request, 'Materia eliminada correctamente.')
        return redirect('lista_materias')
    return render(request, 'directivos/eliminar_materia.html', {'materia': materia})




#Directivo Notificaciones
def notificaciones_directivos(request):
    usuario = get_usuario_from_session(request)
    return render(request,'directivos/notificaciones_directivos.html',{'usuario' : usuario})

#Directivo Periodo
def periodo_consultar_directivos(request):
    usuario = get_usuario_from_session(request)
    return render(request,'directivos/periodo_directivos_consultar.html',{'usuario' : usuario})

def periodo_crear_directivos(request):
    usuario = get_usuario_from_session(request)
    return render(request,'directivos/periodo_directivos_crear.html',{'usuario' : usuario})

#--------------------------------------------------
#Acudiente
#-------------------------------------------------

def dashboard_acudientes(request):
    usuario = get_usuario_from_session(request)
    return render(request, 'acudientes/dashboard_acudientes.html', {'usuario': usuario})

def actividades_acudientes(request):
    usuario = get_usuario_from_session(request)
    return render(request, 'acudientes/actividades_acudientes.html', {'usuario': usuario})

def asistencia_acudientes(request):
    usuario = get_usuario_from_session(request)
    return render(request, 'acudientes/asistencia_acudientes.html', {'usuario': usuario})

def notificaciones_acudientes(request):
    usuario = get_usuario_from_session(request)
    return render(request, 'acudientes/notificaciones_acudientes.html', {'usuario': usuario})

def editar_perfil_acudientes(request):
    usuario = get_usuario_from_session(request)
    return render(request, 'acudientes/editar_perfil_acudientes.html', {'usuario': usuario})

