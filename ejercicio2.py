class Clase:
    atributo = "Hola"

    def mi_metodo (self):

        atributo2 = "mundo"
        self.atributo2 = atributo2
        
        print(f"{self.atributo} {self.atributo2}")


metodo=Clase()

metodo.mi_metodo()