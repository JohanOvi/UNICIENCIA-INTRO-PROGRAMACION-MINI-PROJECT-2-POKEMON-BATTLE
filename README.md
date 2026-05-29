# Mini Proyecto Python 2 - "Pokémon Battle System"

Sistema de batallas Pokémon desarrollado en Python utilizando Programación Orientada a Objetos (OOP).

## Características

* Carga de Pokémons desde un archivo CSV.
* Agregar nuevos Pokémons.
* Modificar Pokémons existentes.
* Eliminar Pokémons.
* Simulación de batallas Pokémon.
* Sistema modular utilizando OOP.

---

# Tecnologías Utilizadas

* Python 3
* Pandas

---

# Instalación

## 1. Clonar el repositorio

```bash
git clone https://github.com/JohanOvi/UNICIENCIA-INTRO-PROGRAMACION-MINI-PROJECT-2-POKEMON-BATTLE.git
```

## 2. Entrar al proyecto

```bash
cd UNICIENCIA-INTRO-PROGRAMACION-MINI-PROJECT-2-POKEMON-BATTLE
```

## 3. Crear entorno virtual

### Windows

```bash
python -m venv .venv
```

### Linux/Mac

```bash
python3 -m venv .venv
```

---

## 4. Activar entorno virtual

### Windows

```bash
.venv\Scripts\activate
```

### Linux/Mac

```bash
source .venv/bin/activate
```

---

## 5. Instalar dependencias

```bash
pip install -r requirements.txt
```

---

# Ejecución

## Forma 1

```bash
python -m pokemon_battle.main
```

## Forma 2 (instalable)

```bash
pip install -e .
```

Luego ejecutar:

```bash
pokemon-battle
```

---

# Estructura del Proyecto

```text
pokemon_battle/
│
├── .venv/
├── pokemon_battle/
│   ├── __init__.py
│   ├── main.py
│   ├── pokemon.py
│   ├── manager.py
│   ├── battle.py
│   └── loader.py
│
├── data/
│   └── pokemon.csv
│
├── requirements.txt
├── setup.py
├── README.md
└── .gitignore
```

---

# Autor

Johan
