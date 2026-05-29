from pokemon_battle.loader import load_pokemons
from pokemon_battle.manager import PokemonManager
from pokemon_battle.battle import Battle
from pokemon_battle.pokemon import Pokemon


def main():

    manager = PokemonManager()

    pokemons = load_pokemons("data/pokemon.csv")

    for pokemon in pokemons:
        manager.add_pokemon(pokemon)

    while True:

        print("""
    1. Ver Pokémons
    2. Agregar Pokémon
    3. Modificar Pokémon
    4. Eliminar Pokémon
    5. Batalla
    6. Salir
        """)

        option = input("Seleccione una opción: ")

        if option == "1":
            manager.show_pokemons()

        elif option == "2":

            name = input("Nombre: ")
            type1 = input("Tipo: ")
            hp = int(input("HP: "))
            attack = int(input("Ataque: "))
            defense = int(input("Defensa: "))
            speed = int(input("Velocidad: "))

            pokemon = Pokemon(
                name,
                type1,
                hp,
                attack,
                defense,
                speed
            )

            manager.add_pokemon(pokemon)

        elif option == "3":

            name = input("Pokémon a modificar: ")
            attack = int(input("Nuevo ataque: "))

            manager.update_pokemon(name, attack=attack)

        elif option == "4":

            name = input("Pokémon a eliminar: ")
            manager.delete_pokemon(name)

        elif option == "5":

            name1 = input("Primer Pokémon: ")
            name2 = input("Segundo Pokémon: ")

            pokemon1 = manager.find_pokemon(name1)
            pokemon2 = manager.find_pokemon(name2)

            if pokemon1 and pokemon2:
                Battle.fight(pokemon1, pokemon2)
            else:
                print("Uno de los pokémons no existe.")

        elif option == "6":
            print("Saliendo del sistema...")
            break

        else:
            print("Opción inválida")


if __name__ == "__main__":
    main()
