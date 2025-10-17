import requests

class PokeGrafo:
    def __init__(self, url):
        self.url = url
        self.grafo = {}

    def construir_grafo(self, chain):
        nombre_actual = chain['species']['name']
        evoluciones = [evo['species']['name'] for evo in chain['evolves_to']]
        self.grafo[nombre_actual] = evoluciones

        for evo in chain['evolves_to']:
            self.construir_grafo(evo)

    def obtener_grafo(self):
       
        respuesta = requests.get(self.url)
        if respuesta.status_code == 200:
            datos = respuesta.json()
            self.construir_grafo(datos['chain'])
            return self.grafo
        else:
            print("Error al acceder a la API:", respuesta.status_code)
            return None
