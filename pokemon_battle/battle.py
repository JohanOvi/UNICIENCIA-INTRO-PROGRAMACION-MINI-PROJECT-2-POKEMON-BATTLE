class Battle:

    @staticmethod
    def fight(pokemon1, pokemon2):

        hp1 = pokemon1.hp
        hp2 = pokemon2.hp

        print(f"\nBatalla: {pokemon1.name} VS {pokemon2.name}\n")

        while hp1 > 0 and hp2 > 0:

            damage1 = max(1, pokemon1.attack - pokemon2.defense // 2)
            hp2 -= damage1

            print(f"{pokemon1.name} hace {damage1} de daño.")
            print(f"HP de {pokemon2.name}: {max(0, hp2)}")

            if hp2 <= 0:
                print(f"\n{pokemon1.name} gana la batalla!")
                return

            damage2 = max(1, pokemon2.attack - pokemon1.defense // 2)
            hp1 -= damage2

            print(f"{pokemon2.name} hace {damage2} de daño.")
            print(f"HP de {pokemon1.name}: {max(0, hp1)}")

            if hp1 <= 0:
                print(f"\n{pokemon2.name} gana la batalla!")
                return