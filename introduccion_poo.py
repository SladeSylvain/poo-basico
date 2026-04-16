#Que es la programacion orentada a objetos ?
#La programacion orientada a objetos son clases con metodos e instancias que permiten darle vida a objetos y llamarlos desde las clases
#en que se diferencia de la programacion estructurada
#al menos desde mi perspectiva se diferencia ya que te permite llamar lineas de codigo sin tener que repetir instancias una y otra vez, por ejemplo crear la clase humano e ir dandole atributos y hacer que cumpla metodos desde las mismas. esto te permite tener un codigo mas limpio
#menciona un ejemplo de vida cotidiana donde se vea reflejado el concepto de objeto
#Clase bicicleta metodo andar en bicicleta

class Perro:
    def __init__(self,nombre,edad,raza):
        self.__nombre = nombre
        self.__edad = edad
        self.__raza = raza

    def guau(self):
        print("Guau!!")
        print("Guau!!")
        print("Guau!!")


    
    def mostrarInfo(self):
        return f"Nombre: {self.__nombre} Edad: {self.__edad} Raza: {self.__raza}"


vichon = Perro("Vichon",13,"Chiwawito")


vichon.guau()
wwt =vichon.mostrarInfo()
print(wwt)



#clase es el molde 
#objeto e instancia es el objeto y instancia es la clase auto
#atributo y estado atributo es el color y el estado es el estado actual del objeto
#metodo y comportamiento el metodo es la actividad que realiza y el comportamiento es lo que sucede

