Basic Application Window:
  Create PySide6 application window
  Create two tabs for Djikstra and A*
  Make sure switching between tabs works
  Create a basic layout for each tab including graph canvas, trace table, and control buttons

Graph Canvas:
  Add node button
  Allows the user to create nodes on the canvas 
  Automatically label nodes "A", "B", "C", "D", "E" etc..
  Remove node button
  Allow nodes to be dragged around the canvas
  Make sure node labels move with the node

Edges and Weights:
  Add an Add Edge Button/Mode
  Allows the user to select two nodes to connect
  Prompt the user to enter an edge weight
  Display the weight beside the edge
  Make edges move automatically when connected nodes are dragged 

Internal Graph Representation:
  Store nodes in a dictionary 
  Store weighted connections in a dictionary
  Keep the visual graph and internal graph data accurate
  Update graph data when nodes are added, nodes are removed, edges are added, edges are removed, and edge weights are changed

Start and End Nodes:
  Allow the user to select a start node
  Allow the user to select an end node
  Visually distinguish start node, end node, and normal nodes
  Prevent the same node from being used as the start and end nodes
  Prevent the algorithm from running until valid start/end nodes exist

Dijkstra's Algorithm
  Use a dictionary to store current shortest distances, previous nodes, visited nodes, and the priority queue
  Find the shortest path between selected start and end nodes
  Calculate total path cost
  Reconstruct the final route
  Handle cases where no route exists
  Test the algorithm on several manually created graphs
  Record the state of Dijkstra's algorithm after each step