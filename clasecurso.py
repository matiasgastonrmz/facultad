class Curso:
    def __init__(self, nombre, codigo, profesor, capacidad_maxima):
        self.nombre = nombre
        self.codigo = codigo
        self.profesor = profesor
        self.capacidad_maxima = int(capacidad_maxima)
        self.estudiantes_inscriptos = []
        
        
    def inscribir_estudiante(self, estudiante):

        if len(self.estudiantes_inscriptos) < self.capacidad_maxima:

            if estudiante not in self.estudiantes_inscriptos:

                self.estudiantes_inscriptos.append(estudiante)
                estudiante.cursos.append(self)

                print("Estudiante inscripto correctamente")

            else:
                print("El estudiante ya está inscripto")

        else:
            print("No hay cupos disponibles")
            
            
    def dar_baja_estudiante(self, estudiante):

        if estudiante in self.estudiantes_inscriptos:

            self.estudiantes_inscriptos.remove(estudiante)
            estudiante.cursos.remove(self)

            print("Estudiante dado de baja")

        else:
            print("El estudiante no está inscripto")
            
    
    def mostrar_estado(self):

        print(f"\nCurso: {self.nombre}")
        print(f"Código: {self.codigo}")
        print(f"Profesor: {self.profesor}")

        print(
            f"Inscriptos: {len(self.estudiantes_inscriptos)}"
        )

        cupos = (
            self.capacidad_maxima -
            len(self.estudiantes_inscriptos)
        )

        print(f"Cupos disponibles: {cupos}")

        if self.estudiantes_inscriptos:

            print("Estudiantes:")

            for estudiante in self.estudiantes_inscriptos:
                print(
                    f"- {estudiante.nombre} "
                    f"{estudiante.apellido}"
                )

        else:
            print("No hay estudiantes inscriptos")