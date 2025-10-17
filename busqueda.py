class Busqueda:
    def __init__(self, lista_ordenada):
        self.lista = lista_ordenada

    def binaria_recursiva(self, objetivo, izquierda=0, derecha=None):
        if derecha is None:
            derecha = len(self.lista) - 1

        # Caso base: no encontrado
        if izquierda > derecha:
            return False

        medio = (izquierda + derecha) // 2
        valor_medio = self.lista[medio]

        if valor_medio == objetivo:
            return True
        elif valor_medio < objetivo:
            return self.binaria_recursiva(objetivo, medio + 1, derecha)
        else:
            return self.binaria_recursiva(objetivo, izquierda, medio - 1)
