def read_file(path):
    canciones_list = []
    try:
        with open(path, 'r', encoding='utf-8') as file:
            for line in file.readlines():
                canciones_list.append(line.strip())
        canciones_list.sort()
        return canciones_list
    except FileNotFoundError:
        print(f"Archivo no encontrado en la ruta: {path}")
        return canciones_list


def write_file(path, canciones_list):
    try:
        with open(path, 'w', encoding='utf-8') as file:
            for line in canciones_list:
                file.write(line + "\n")
    except FileNotFoundError:
        print(f"Archivo no encontrado en la ruta: {path}")

def main():
    source_path = r"C:\Users\klobo\OneDrive\Documentos\DUAD\S8\Lista Canciones sin ordenar.txt"
    destination_path = r"C:\Users\klobo\OneDrive\Documentos\DUAD\S8\Lista Canciones ordenadas.txt"
    try:    
        write_file(destination_path, read_file(source_path))
        print("Proceso completado")
    except Exception as e:
        print(f"Error en main: {e}")

main()