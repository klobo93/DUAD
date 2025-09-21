import csv

def recoleccion_datos():
    videojuegos_list = []
    headers = ["nombre", "genero", "desarrollador", "clasificacion"]
    try:
        while True:
            print("\nIngrese la informacion del videojuego:")
            nombre = input("Nombre: ")
            genero = input("Genero: ")
            desarrollador = input("Desarrollador: ")
            clasificacion = input("Clasificacion ESRB: ")

            videojuego = {
                "nombre": nombre,
                "genero": genero,
                "desarrollador": desarrollador,
                "clasificacion": clasificacion
            }
            videojuegos_list.append(videojuego)

            otro_juego = input("Desea ingresar otro videojuego? (si/no): ").strip().lower()
            if otro_juego != 'si':
                escribir_tsv(videojuegos_list, headers)
                break
    
    except Exception as e:
        print(f"Error al ingresar los datos: {e}")

def escribir_tsv(videojuegos_list,headers):
    filepath = r"C:\Users\klobo\OneDrive\Documentos\DUAD\S8\videojuegos_alternativo.tsv"
    try:        
        with open(filepath, "w", encoding="utf-8") as file:
            writer = csv.DictWriter(file, delimiter= '\t', fieldnames=headers)
            writer.writeheader()
            writer.writerows(videojuegos_list)

        print(f"Archivo {filepath} se creo correctamente.")
    
    except Exception as e:
        print(f"Error al escribir el archivo CSV: {e}")

def main():
    try:
        recoleccion_datos()
    except Exception as e:
        print(f"Error en main: {e}")  

main()
