from grafos import PokeGrafo
from busqueda import Busqueda

def mostrar_menu():
    print(" MENÚ PRINCIPAL ")
    print("1. Obtener grafo de evolución")
    print("2. Mostrar lista de Pokémon")
    print("3. Buscar Pokémon ")
    print("4. Salir")

if __name__ == "__main__":
    url = "https://pokeapi.co/api/v2/evolution-chain/1/"
    grafo_pokemon = None
    nombres_pokemon = []

    while True:
        mostrar_menu()
        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            poke_grafo = PokeGrafo(url)
            grafo_pokemon = poke_grafo.obtener_grafo()
            if grafo_pokemon:
                print("Grafo de evolución obtenido:")
                print(grafo_pokemon)
            else:
                print("No se pudo obtener el grafo.")

        elif opcion == "2":
            if grafo_pokemon:
                nombres_pokemon = sorted(grafo_pokemon.keys())
                print("ista ordenada de Pokémon:")
                print(nombres_pokemon)
            else:
                print("Primero obtén el grafo con la opción 1.")

        elif opcion == "3":
            if not grafo_pokemon:
                print(" Primero obtén el grafo con la opción 1.")
            else:
                if not nombres_pokemon:
                    nombres_pokemon = sorted(grafo_pokemon.keys())

                pokemon_a_buscar = input("Escribe el nombre del Pokémon: ").lower()
                buscador = Busqueda(nombres_pokemon)

                if buscador.binaria_recursiva(pokemon_a_buscar):
                    print(f"El Pokémon '{pokemon_a_buscar}' SÍ está en la cadena de evolución.")
                else:
                    print(f" El Pokémon '{pokemon_a_buscar}' NO está en la cadena de evolución.")

        elif opcion == "4":
            print("Saliendo del programa...")
            break

        else:
            print("Opción no válida, intente de nuevo.")
