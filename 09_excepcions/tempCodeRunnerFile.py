from pathlib import Path
from tempfile import TemporaryDirectory

def mostrarArchivo(ruta):
        try:
            with open(ruta,'r', encoding="utf-8") as file:
                data = file.read()
        except FileNotFoundError:
            print("El archivo no existe")
        else:
            print(data)
        finally:
            print("Intent acabat")


with TemporaryDirectory() as carpeta:
    ruta=Path(carpeta) / 'absent.txt'
    mostrarArchivo(ruta)

    with open(ruta,'w',encoding='utf-8') as file:
        file.write('T1=21.5')
    mostrarArchivo(ruta)