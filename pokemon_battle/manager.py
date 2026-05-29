class PokemonManager:

    def __init__(self):
        self.pokemons = []

    def add_pokemon(self, pokemon):
        self.pokemons.append(pokemon)

    def show_pokemons(self):
        for pokemon in self.pokemons:
            pokemon.show_info()

    def find_pokemon(self, name):
        for pokemon in self.pokemons:
            if pokemon.name.lower() == name.lower():
                return pokemon
        return None

    def delete_pokemon(self, name):
        pokemon = self.find_pokemon(name)

        if pokemon:
            self.pokemons.remove(pokemon)
            print("Pokémon eliminado.")
        else:
            print("Pokémon no encontrado.")

    def update_pokemon(self, name, attack=None, hp=None):
        pokemon = self.find_pokemon(name)

        if pokemon:
            if attack:
                pokemon.attack = attack

            if hp:
                pokemon.hp = hp

            print("Pokémon actualizado.")
        else:
            print("Pokémon no encontrado.")