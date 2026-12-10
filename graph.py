import networkx as nx

G = nx.Graph()
G.add_nodes_from([
    "Hemanth",
    "Rahul",
    "Kiran",
    "Arun",
    "Vijay"
])
G.add_edges_from([
    ("Hemanth", "Rahul"),
    ("Hemanth", "Kiran"),
    ("Rahul", "Arun"),
    ("Kiran", "Vijay"),
    ("Arun", "Vijay")
])
print("Nodes:", G.nodes())

print("Edges:", G.edges())

print("Number of Nodes:", G.number_of_nodes())

print("Number of Edges:", G.number_of_edges())

bfs_result = list(
    nx.bfs_tree(G, source="Hemanth").nodes()
)

print("BFS Traversal:", bfs_result)