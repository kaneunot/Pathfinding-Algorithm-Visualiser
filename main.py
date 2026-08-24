import sys

from PySide6.QtWidgets import QApplication, QMainWindow, QTabWidget, QWidget

app = QApplication(sys.argv)

window = QMainWindow()
window.setWindowTitle("Pathfinding Algorithm Visualiser")
window.resize(1000,800)
window.show()

tabs = QTabWidget()

dijkstra_tab = QWidget()
astar_tab = QWidget()

tabs.addTab(dijkstra_tab, "Dijkstra's Algorithm")
tabs.addTab(astar_tab, "A* Algorithm")
window.setCentralWidget(tabs)

app.exec()