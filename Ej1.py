# Ejercicio 1
# Crear un programa donde:
# Crear una clase: Alumno
# crear sus atributos: Nombre, Apellido, Edad y Curso
# crearle un método: programar (), que imprima  “ el alumno (nombre) está programando”
# Crear el objeto Alumno instanciando con el método programar()
# Los datos solicitados que el alumno completará, tiene que ser indistinto si es en mayuscula o minuscula
# Enviar el código del repositorio en la entrega.


class Alumno:
    def __init__(self, nombre, apellido, edad, curso):
        self.nombre = nombre
        self.apellido = apellido
        self.edad = edad
        self.curso = curso

    def programar(self):
        print(f"El alumno {self.nombre} está programando")


nombre = input("Ingrese el nombre del alumno: ")
apellido = input("Ingrese el apellido del alumno:")
edad = int(input("Ingrese la edad del alumno:"))
curso = input("Ingrese el curso del alumno:")
a1 = Alumno(nombre, apellido, edad, curso)
a1.programar()
