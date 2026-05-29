from dataclasses import dataclass

@dataclass
class Pokemon:
    name: str
    type1: str
    hp: int
    attack: int
    defense: int
    speed: int

    def show_info(self):
        print(f"""
          Nombre: {self.name}
          Tipo: {self.type1}
          HP: {self.hp}
          Ataque: {self.attack}
          Defensa: {self.defense}
          Velocidad: {self.speed}
        """)