class Mago:
    def hechizos(self):
        print("Lanzando hechizos")


class Guerrero:
    def defensa(self):
        print("Defendiendo")


class Elfo:
    def aura(self):
        print("Usando aura")


class DarkLord(Guerrero, Elfo):
    def hechizos(self):
        print("Lanzando hechizos oscuros")


dl = DarkLord()
dl.defensa()  # heredado de Guerrero
dl.aura()  # heredado de Elfo
dl.hechizos()

print("---")


class DarkLord2(Elfo, Guerrero):
    def hechizos(self):
        print("Lanzando hechizos oscuros")


dl2 = DarkLord2()
dl2.defensa()
dl2.aura()
dl2.hechizos()
