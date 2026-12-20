         #Integrantes
#-Delgado Bajaña Bolivar Abelardo
#-Cedeño Rosero Hillary Mery
#-Espin Monserrate Maite Solange
#- Morales Jordan José Abraham
#-Rivera Choez Angie Lisseth
#-Rodriguez Párraga Marjorie Katherine
#- Quintuña Vera Luis Alejandro
from PySide6.QtWidgets import QDialog

from lavanderia.Dominio.lavado_estandar import LavadoEstandar
from lavanderia.GUI.vtn_principal import Ui_Dialog


from PySide6.QtWidgets import QDialog

from lavanderia.Dominio.lavado_estandar import LavadoEstandar
from lavanderia.GUI.vtn_principal import Ui_Dialog


class Producto(QDialog):
    def __init__(self, servicio=None, cantidad=None, parent=None):
        super().__init__(parent)
        self.ui = Ui_Dialog()
        self.ui.setupUi(self)

        self.servicio = servicio
        self.cantidad = cantidad

        if self.servicio is not None and self.cantidad is not None:
            self._mostrar_datos_servicio()

    def _mostrar_datos_servicio(self):
        costo = self.servicio.calcular_costo(self.cantidad)
        tiempo = self.servicio.calcular_tiempo(self.cantidad)

        self.ui.text_nombre.setText(str(self.servicio.nombre))
        self.ui.text_nombre_2.setText(f"${costo:.2f}")
        self.ui.text_nombre_3.setText(f"{tiempo:g} h")
        self.ui.text_nombre_4.setText(f"{self.cantidad:g} {self.servicio.unidad()}")