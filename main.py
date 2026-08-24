import sys

from PySide6.QtWidgets import QApplication, QMainWindow, QTabWidget, QWidget, QGraphicsScene, QGraphicsView, QHBoxLayout, QTableWidget

app = QApplication(sys.argv)

# windows
window = QMainWindow()
window.setWindowTitle("Pathfinding Algorithm Visualiser")
window.resize(1400,800)
window.show()

#tabs 
tabs = QTabWidget()

dijkstra_tab = QWidget()
astar_tab = QWidget()

tabs.addTab(dijkstra_tab, "Dijkstra's Algorithm")
tabs.addTab(astar_tab, "A* Algorithm")
window.setCentralWidget(tabs)

#graphs
dijkstra_graph = QGraphicsScene()
dijkstra_view = QGraphicsView(dijkstra_graph)

dijkstra_layout = QHBoxLayout()
dijkstra_layout.addWidget(dijkstra_view)
dijkstra_tab.setLayout(dijkstra_layout)

astar_graph = QGraphicsScene()
astar_view = QGraphicsView(astar_graph)

astar_layout = QHBoxLayout()
astar_layout.addWidget(astar_view)
astar_tab.setLayout(astar_layout)

#tracetables
dijkstra_table = QTableWidget()
dijkstra_layout.addWidget(dijkstra_table)

astar_table = QTableWidget()
astar_layout.addWidget(astar_table)

#dijkstra graph
dijkstra_graph.addText("Dijkstra's Algorithm Graph")


#dijkstra table
dijkstra_table.setRowCount(5)
dijkstra_table.setColumnCount(3)

app.exec()