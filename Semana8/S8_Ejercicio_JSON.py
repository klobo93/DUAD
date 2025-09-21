import json

def read_pokemones(file_path):
    try:
        with open(file_path, 'r', encoding='utf-8') as file:
            return json.load(file)
    except FileNotFoundError:
        print("Error!! Archivo JSON no encontrado en la ruta especificada.")
        return []
    except json.JSONDecodeError:
        print("Archivo JSON con formato inválido.")
        return []
    except Exception as e:
        print(f"Error: {e}")
        return []

def create_new_pokemon():
    try:
        name = input("Ingrese el nombre del Pokemon: ")
        types = input("Ingrese el tipo (por favor separar por coma si hay mas de uno): ").split(',')

        print("Ingrese los valores base:")
        hp = int(input("HP: "))
        atk = int(input("Attack: "))
        dfs = int(input("Defense: "))
        sp_atk = int(input("Sp. Attack: "))
        sp_dfs = int(input("Sp. Defense: "))
        speed = int(input("Speed: "))

        return {
            "name": {
                "english": name.strip()
            },
            "type": [type.strip() for type in types],
            "base": {
                "HP": hp,
                "Attack": atk,
                "Defense": dfs,
                "Sp. Attack": sp_atk,
                "Sp. Defense": sp_dfs,
                "Speed": speed
            }
        }
    except ValueError:
        print("Error: los valores base deben ser numeros enteros, intente nuevamente.")
        return create_new_pokemon()
    except Exception as e:
        print(f"Error: {e}")
        return None

def save_pokemones(file_path, list_pokemones):
    try:
        with open(file_path, 'w', encoding='utf-8') as file:
            json.dump(list_pokemones, file, indent=2, ensure_ascii=False)
    except Exception as e:
        print(f"Error: {e}")

def main():
    try:
        path = r"C:\Users\klobo\OneDrive\Documentos\DUAD\S8\pokemones.json"
        pokemones = read_pokemones(path)
        
        new_pokemon = create_new_pokemon()
        if new_pokemon:
            pokemones.append(new_pokemon)
            save_pokemones(path, pokemones)
            print("Nuevo Pokemon agregado correctamente!")
        else:
            print("No se agrego ningun Pokemon. Intente nuevamente.")
    except Exception as e:
        print(f"Error en Main: {e}")

main()
