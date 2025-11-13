
import sys
import subprocess
import csv
from PyQt5.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QPushButton,
    QTableWidget, QTableWidgetItem, QMessageBox
)


class VisorSQL(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Visor SQL - PyQt5")
        self.resize(800, 500)

        layout = QVBoxLayout(self)

        # Tabla
        self.table = QTableWidget()
        self.table.verticalHeader().setVisible(False)
        layout.addWidget(self.table)

        # Botón
        boton = QPushButton("Ejecutar consulta SQL")
        boton.clicked.connect(self.ejecutar_sql)
        layout.addWidget(boton)

    def ejecutar_sql(self):
        sql_file = "/home/octopus/Documents/sql/bufer.sql"
        csv_path = "/home/octopus/Documents/sql/resultado.csv"

        # Ejecutar sqlcmd y exportar resultado a CSV
        cmd = [
            "sqlcmd",
            "-S", "localhost",
            "-U", "SA",
            "-P", "TuContraseña123!",
            "-i", sql_file,
            "-s", ",",   # separador CSV
            "-W",        # quita espacios extras
            "-o", csv_path  # guarda salida en archivo
        ]

        try:
            subprocess.run(cmd, check=True)
        except subprocess.CalledProcessError as e:
            QMessageBox.critical(self, "Error", f"Error ejecutando SQLCMD:\n{e}")
            return

        # Leer CSV generado
        try:
            with open(csv_path, newline='', encoding='utf-8') as f:
                reader = csv.reader(f)
                rows = [row for row in reader if row and "Changed database" not in row[0] and "rows affected" not in row[0]]
        except Exception as e:
            QMessageBox.critical(self, "Error", f"No se pudo leer el CSV:\n{e}")
            return

        if not rows:
            QMessageBox.warning(self, "Sin datos", "No se encontraron resultados válidos.")
            return

        # La primera fila son los encabezados
        headers = rows[0]
        data = rows[1:]

        self.table.setColumnCount(len(headers))
        self.table.setRowCount(len(data))
        self.table.setHorizontalHeaderLabels(headers)

        # Rellenar tabla
        for i, row in enumerate(data):
            for j, value in enumerate(row):
                self.table.setItem(i, j, QTableWidgetItem(value))


if __name__ == "__main__":
    app = QApplication(sys.argv)
    win = VisorSQL()
    win.show()
    sys.exit(app.exec_())
