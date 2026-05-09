from ObjectDetector import ObjectDetector
import os

def main():
    while True:
        print("\n¡Bienvenido al Detector de Objetos Mágico!")
        print("(Escribe 'salir' para terminar)\n")
        file_name: str = input("Ingresa el nombre de la imagen (debe existir en la carpeta /imgs): ").strip()
        
        if file_name.lower() == "salir":
            print("¡Hasta luego!")
            break

        if not validate_input(file_name): 
            continue

        try:
            detector: ObjectDetector = ObjectDetector(file_name)
            detector.detect_objects()

            print(f"Cantidad de objetos detectados: {detector.object_quantity}")
            
            name: str; ext: str
            name, ext = os.path.splitext(file_name)
            output_file: str = f"imgs/{name}_detected{ext}"
            detector.save_matrix_as_image(output_file)

            print(f"¡Imagen generada exitosamente! Guardada como: {output_file}")
            break
        except Exception as e:
            print(f"Error al procesar la imagen: {e}")
            continue
    
"""Valida que el archivo ingresado exista y sea un string válido."""
def validate_input(file_name: str) -> bool:
    if not file_name:
        print("Error: el nombre no puede estar vacío.")
        return False
    
    if not isinstance(file_name, str):
        print("Error: debe ingresar un string.")
        return False
    
    file_path = f"imgs/{file_name}"
    if not os.path.isfile(file_path):
        print(f"Error: el archivo '{file_name}' no existe en la carpeta imgs/.")
        return False
    
    return True
        

if __name__ == "__main__":
    main()