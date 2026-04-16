class Persona:
    cedula = "waffles"
    nombre = "Mr"
    apellido = "Mckenly"

    def ejercicio(self):
        print(f" mi amigo se llama {self.cedula} {self.nombre} {self.apellido}")


miPersona = Persona()
miPersona.ejercicio()