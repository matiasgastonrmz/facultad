from clasefacultad import Facultad

facultad = Facultad()


def Menu():
    
    while True:
        
        try:

            print("\n--- SISTEMA DE FACULTAD ---")
            print("1. Agregar estudiante")
            print("2. Agregar curso")
            print("3. Inscribir estudiante")
            print("4. Dar de baja estudiante")
            print("5. Mostrar cursos")
            print("6. Mostrar estudiantes")
            print("7. Salir")

            opcion = input("Seleccione una opción: ")
            
            if not opcion:
                raise ValueError("Debe ingresar una opción")
                
            if not opcion.isdigit():
                raise ValueError("Solo puede ingresar números")
                
            opcion = int(opcion)

            if opcion < 1 or opcion > 7:
                raise ValueError("La opción debe estar entre 1 y 7")
            
            if opcion == 1:

                nombre = input("Nombre: ").strip()
                apellido = input("Apellido: ").strip()
                matricula = input("Matrícula: ").strip()
                carrera = input("Carrera: ").strip()
                
                if not nombre.strip():
                    raise ValueError("El nombre no puede estar vacío")

                if not apellido.strip():
                    raise ValueError("El apellido no puede estar vacío")
                        
                if facultad.buscar_estudiante(matricula):
                    raise ValueError("Esa matricula ya existe")
                        
                # solo números
                if not matricula.isdigit():
                    raise ValueError("La matricula solo puede contener números")
                
                if not carrera.strip():
                    raise ValueError("La carrera no puede estar vacío")

                facultad.agregar_estudiante(nombre, apellido, matricula, carrera)
                
            elif opcion == 2:

                nombre = input("Nombre del curso: ").strip()
                codigo = input("Código del curso: ").strip()
                profesor = input("Profesor: ").strip()
                capacidad = input("Capacidad máxima: ").strip()
                
                if not nombre.strip():
                    raise ValueError("El nombre no puede estar vacío")
                
                if facultad.buscar_curso(codigo):
                    raise ValueError("Ese codigo ya existe")
                        
                if not codigo.isdigit():
                    raise ValueError("El codigo solo puede contener números")
                
                if not profesor.strip():
                    raise ValueError("El campo profesor no puede estar vacío")
                
                if not capacidad.isdigit():
                    raise ValueError("La capacidad solo puede contener números")

                facultad.agregar_curso(nombre, codigo, profesor, capacidad)
                
            elif opcion == 3:

                matricula = input("Matrícula del estudiante: ").strip()
                codigo = input("Código del curso: ").strip()
                
                if not matricula.isdigit():
                    raise ValueError("La matricula solo puede contener números")
                
                if not codigo.isdigit():
                    raise ValueError("El codigo solo puede contener números")

                facultad.inscribir_estudiante(matricula, codigo)
                
            elif opcion == 4:

                matricula = input("Matrícula del estudiante: ").strip()
                codigo = input("Código del curso: ").strip()
                
                if not matricula.isdigit():
                    raise ValueError("La matricula solo puede contener números")
                
                if not codigo.isdigit():
                    raise ValueError("El codigo solo puede contener números")

                facultad.dar_baja(matricula, codigo)
                
            elif opcion == 5:
                
                print("LOS CURSOS EN SISTEMA SON: ")

                facultad.mostrar_cursos()
                
            elif opcion == 6:
                
                print("LOS ESTUDIANTES EN SISTEMA SON: ")

                facultad.mostrar_estudiantes()
                
            elif opcion == 7:

                print("Saliendo del sistema...")
                break
            
        except Exception as e:
            print("Error en menu:", e)
    
Menu()