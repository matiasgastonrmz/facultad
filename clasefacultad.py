from claseestudiante import Estudiante
from clasecurso import Curso


class Facultad:
    def __init__(self):
        self.estudiantes = []
        self.cursos = []
        
    def agregar_estudiante(self, nombre, apellido, matricula, carrera):
        
        estudiante = Estudiante(nombre, apellido, matricula, carrera)
        self.estudiantes.append(estudiante)
        print("Estudiante agregado correctamente")
        
    def agregar_curso(self, nombre, codigo, profesor, capacidad):
        
        curso = Curso(nombre, codigo, profesor, capacidad)
        self.cursos.append(curso)
        print("Curso agregado correctamente")
        
    def buscar_estudiante(self, matricula):

        for estudiante in self.estudiantes:
            if estudiante.matricula == matricula:
                return estudiante
        return None
    
    def buscar_curso(self, codigo):

        for curso in self.cursos:
            if curso.codigo == codigo:
                return curso
        return None
    
    def inscribir_estudiante(self, matricula, codigo_curso):
        estudiante = self.buscar_estudiante(matricula)
        curso = self.buscar_curso(codigo_curso)

        if estudiante and curso:
            curso.inscribir_estudiante(estudiante)
        else:
            print("Estudiante o curso no encontrado")
            
    def dar_baja(self, matricula, codigo_curso):
        estudiante = self.buscar_estudiante(matricula)
        curso = self.buscar_curso(codigo_curso)

        if estudiante and curso:
            curso.dar_baja_estudiante(estudiante)
        else:
            print("Estudiante o curso no encontrado")
            
    def mostrar_estudiantes(self):

        if not self.estudiantes:
            print("No hay estudiantes")
            return

        for estudiante in self.estudiantes:
            estudiante.mostrar_info()
            
    def mostrar_cursos(self):

        if not self.cursos:
            print("No hay cursos")
            return

        for curso in self.cursos:
            curso.mostrar_estado()
            
    