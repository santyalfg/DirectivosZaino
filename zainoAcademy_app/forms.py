from django import forms
from .models import (
    TipoUsuario, Usuario, Curso, Estudiantes, Acudiente, Directivos, 
    Matricula, Profesores, Actividad, MaterialApoyo, 
    Materia, Asistencia
)


# USUARIOOS
class TipoUsuarioForm(forms.ModelForm):
    class Meta:
        model = TipoUsuario
        fields = '__all__'

class UsuarioForm(forms.ModelForm):
    class Meta:
        model = Usuario
        fields = '__all__'
        widgets = {
            'fecha_registro': forms.DateInput(attrs={'type': 'date'})
        }
        labels = {
            'Us_nombre' : 'Nombre de Usuario',
            'Us_contraseña' : 'Contraseña de Usuario',
            'TipoUsuario' : 'Tipo de Usuario'
        }



class EstudiantesForm(forms.ModelForm):
    class Meta:
        model = Estudiantes
        exclude = ['Estudiantes_Est_id']
        labels = {
            'Est_id' : 'Nombre de Estudiante',
            'Est_direccion' : 'Dirección de Estudiante',
            'Est_añoAcademico' : 'Año académico de Estudiante',
            'Est_tipoJornada' : 'Tipo de jornada',
            'Est_enfermedad' : 'Enfermedad',
            'Est_eps' : 'Eps de Estudiante',
            'Est_colegioAnterior' : 'Colegio anterior',
            'Usuario_us_id' : 'Usuario',
            'Curso_cur_id' : 'Curso'
        }

class AcudienteForm(forms.ModelForm):
    class Meta:
        model = Acudiente
        exclude = ['Acudiente_Acu_id']
        labels = {
        'Usuario_Us_id' :  'Usuario',
        'Estudiantes_Est_id' : 'Estudiante a cargo' 
        }

class DirectivosForm(forms.ModelForm):
    class Meta:
        model = Directivos
        exclude = ['Directivos_Dir_id']
        labels = {
            'Us_id' : 'Nombre de Usuario',
            'Dir_cargo' : 'Cargo de Directivo',
            'Dir_telefono' : 'Telefono de Directivo'
        }



#MATRRICULA


class MatriculaForm(forms.ModelForm):
    class Meta:
        model = Matricula
        fields = [
            'Estudiantes_Est',
            'Directivos_Dir',
            'Mat_nivel',
            'Mat_fecha',
            'Mat_estado',
            'Mat_metodo_pago',
            'Mat_comprobante',
            'Mat_valor',
            'Mat_fecha_pago'
        ]
        widgets = {
            'Mat_fecha': forms.DateInput(attrs={'type': 'date'}),
            'Mat_fecha_pago': forms.DateInput(attrs={'type': 'date'}),
        }
        labels = {
            'Estudiantes_Est': 'Nombre estudiante',
            'Directivos_Dir': 'Nombre directivo',
            'Mat_nivel': 'Nivel de matrícula',
            'Mat_fecha': 'Fecha de matrícula',
            'Mat_estado': 'Estado',
            'Mat_metodo_pago': 'Método de pago',
            'Mat_comprobante': 'Comprobante',
            'Mat_valor': 'Valor',
            'Mat_fecha_pago': 'Fecha de pago'
        }


#Cursos

class CursoForm(forms.ModelForm):
    class Meta:
        model = Curso
        fields = '__all__'


#Materia 

class MateriaForm(forms.ModelForm):
    class Meta:
        model = Materia
        fields = '__all__'