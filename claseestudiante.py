class Estudiante:
    
    contador_id = 1

    def __init__(self, nombre, apellido, matricula, carrera):
        self.id = Estudiante.contador_id
        Estudiante.contador_id += 1

        self.nombre = nombre
        self.apellido = apellido
        self.matricula = matricula
        self.carrera = carrera
        self.cursos = []
        
    def mostrar_info(self):

        print(f"ID: {self.id}")
        print(f"Nombre: {self.nombre} {self.apellido}")
        print(f"Matrícula: {self.matricula}")
        print(f"Carrera: {self.carrera}")

        if self.cursos:
            print("Cursos inscriptos:")

            for curso in self.cursos:
                print(f"- {curso.nombre}")
        else:
            print("No está inscripto en cursos")
        
        
