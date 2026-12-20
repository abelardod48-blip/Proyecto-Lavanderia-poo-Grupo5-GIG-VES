         #Integrantes
#-Delgado Bajaña Bolivar Abelardo
#-Cedeño Rosero Hillary Mery
#-Espin Monserrate Maite Solange
#- Morales Jordan José Abraham
#-Rivera Choez Angie Lisseth
#-Rodriguez Párraga Marjorie Katherine
#- Quintuña Vera Luis Alejandro

from lavanderia.Dominio.cliente import Cliente
from lavanderia.Dominio.servicio import Servicio


class Pedido:
    def __init__(self, cliente):
        if not isinstance(cliente, Cliente):
            raise ValueError("El pedido debe asociarse a un objeto Cliente válido")
        self._cliente = cliente
        self._items = []  # lista de (servicio, cantidad)

    @property
    def cliente(self):
        return self._cliente

    @property
    def items(self):
        return list(self._items)

    def agregar_servicio(self, servicio, cantidad):
        if not isinstance(servicio, Servicio):
            raise ValueError("El servicio debe ser una instancia de Servicio")
        if isinstance(cantidad, bool) or not isinstance(cantidad, (int, float)) or cantidad <= 0:
            raise ValueError("La cantidad debe ser mayor a 0")
        self._items.append((servicio, cantidad))

    # aquí se usa el polimorfismo: cada servicio calcula a su manera
    def calcular_total(self):
        total = 0
        for servicio, cantidad in self._items:
            total += servicio.calcular_costo(cantidad)
        return total

    # el pedido está listo cuando termina el servicio que más demora
    def calcular_tiempo_entrega(self):
        if not self._items:
            return 0
        tiempos = []
        for servicio, cantidad in self._items:
            tiempos.append(servicio.calcular_tiempo(cantidad))
        return max(tiempos)

    def mostrar_resumen(self):
        print(f"Cliente: {self._cliente.nombre} - Tel: {self._cliente.telefono}")
        if not self._items:
            print("  Sin servicios agregados.")
        for servicio, cantidad in self._items:
            costo = servicio.calcular_costo(cantidad)
            print(f"  {servicio.nombre}: {cantidad} {servicio.unidad()} -> ${costo:.2f}")
        print(f"Total a pagar: ${self.calcular_total():.2f}")
        print(f"Tiempo de entrega: {self.calcular_tiempo_entrega():.1f} horas")


if __name__ == "__main__":
    from Dominio.cliente import Cliente
    from Dominio.lavado_estandar import LavadoEstandar
    from Dominio.lavado_seco import LavadoSeco
    from Dominio.planchado import Planchado

    cliente = Cliente("María Torres", "0991234567")
    pedido = Pedido(cliente)

    pedido.agregar_servicio(LavadoEstandar(), 8)
    pedido.agregar_servicio(LavadoSeco(delicado=True), 2)
    pedido.agregar_servicio(Planchado(), 5)

    print("===== PEDIDO =====")
    pedido.mostrar_resumen()