         #Integrantes
#-Delgado Bajaña Bolivar Abelardo
#-Cedeño Rosero Hillary Mery
#-Espin Monserrate Maite Solange
#- Morales Jordan José Abraham
#-Rivera Choez Angie Lisseth
#-Rodriguez Párraga Marjorie Katherine
#- Quintuña Vera Luis Alejandro

from pathlib import Path

RUTA_ARCHIVO = Path(__file__).resolve().parent / "pedido.txt"


def leer_pedidos(ruta: Path = RUTA_ARCHIVO):
    try:
        with open(ruta, "r", encoding="utf-8") as archivo:
            lineas = archivo.readlines()
        for linea in lineas:
            print(linea, end="")
    except FileNotFoundError:
        print("Aún no existe el archivo de pedidos guardado.")
    except Exception as e:
        print(e)


if __name__ == "__main__":
    leer_pedidos()