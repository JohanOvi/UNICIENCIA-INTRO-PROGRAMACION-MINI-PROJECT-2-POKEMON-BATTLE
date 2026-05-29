import pandas as pd
from pokemon_battle.pokemon import Pokemon


def load_pokemons(csv_path):

    data = pd.read_csv(csv_path)

    pokemons = []

    for _, row in data.iterrows():

        pokemon = Pokemon(
            name=row['name'],
            type1=row['type_1'],
            hp=row['hp'],
            attack=row['attack'],
            defense=row['defense'],
            speed=row['speed']
        )

        pokemons.append(pokemon)

    return pokemons