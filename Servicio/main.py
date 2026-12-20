         #Integrantes
#-Delgado Bajaña Bolivar Abelardo
#-Cedeño Rosero Hillary Mery
#-Espin Monserrate Maite Solange
#- Morales Jordan José Abraham
#-Rivera Choez Angie Lisseth
#- Rodriguez Párraga Marjorie Katherine
#- Quintuña Vera Luis Alejandro
import sys
from PySide6.QtWidgets import QApplication

from lavanderia.Servicio.Producto import Producto


def main():
    app = QApplication(sys.argv)
    ventana_principal = Producto()
    ventana_principal.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()