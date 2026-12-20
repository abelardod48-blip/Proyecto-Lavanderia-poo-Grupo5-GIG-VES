         #Integrantes
#-Delgado Bajaña Bolivar Abelardo
#-Cedeño Rosero Hillary Mery
#-Espin Monserrate Maite Solange
#- Morales Jordan José Abraham
#-Rivera Choez Angie Lisseth
#-Rodriguez Párraga Marjorie Katherine
#- Quintuña Vera Luis Alejandro
from pathlib import Path

from lavanderia.Dominio.cliente import Cliente
from lavanderia.Dominio.lavado_estandar import LavadoEstandar
from lavanderia.Dominio.lavado_seco import LavadoSeco
from lavanderia.Dominio.pedido import Pedido
from lavanderia.Dominio.planchado import Planchado

RUTA_ARCHIVO = Path(__file__).resolve().parent / "pedido.txt"


def guardar_pedido(pedido: Pedido, ruta: Path = RUTA_ARCHIVO):
    lineas = [
        f"Cliente: {pedido.cliente.nombre} - Tel: {pedido.cliente.telefono}",
    ]
    for servicio, cantidad in pedido.items:
        costo = servicio.calcular_costo(cantidad)
        tiempo = servicio.calcular_tiempo(cantidad)
        lineas.append(
            f"Servicio: {servicio.nombre} | Cantidad: {cantidad:g} {servicio.unidad()} "
            f"| Costo: ${costo:.2f} | Tiempo: {tiempo:g} h"
        )
    lineas.append(f"Total: ${pedido.calcular_total():.2f}")
    lineas.append(f"Tiempo entrega: {pedido.calcular_tiempo_entrega():.1f} h")
    lineas.append("-" * 40 + "\n")

    texto = "\n".join(lineas)
    archivo = None
    try:
        with open(ruta, "a+", encoding="utf-8") as archivo:
            archivo.write(texto)
    except Exception:
        print("Error al guardar el archivo.")
    else:
        print("Guardado correctamente.")
    finally:
        if archivo and not archivo.closed:
            archivo.close()


if __name__ == "__main__":
    cliente = Cliente("María Torres", "0991234567")
    pedido = Pedido(cliente)
    pedido.agregar_servicio(LavadoEstandar(), 8)
    pedido.agregar_servicio(LavadoSeco(delicado=True), 2)
    pedido.agregar_servicio(Planchado(), 5)
    guardar_pedido(pedido)