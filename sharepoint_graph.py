import networkx as nx

G = nx.DiGraph()
# Create Department Nodes
G.add_node("IT", type="Department")
G.add_node("HR", type="Department")
G.add_node("Finance", type="Department")

# Create Employee Nodes
G.add_node("Rahul", type="Employee")
G.add_node("Kiran", type="Employee")
G.add_node("Arun", type="Employee")
G.add_node("Vijay", type="Employee")

# Create Lookup Relationships
G.add_edge("Rahul", "IT")
G.add_edge("Kiran", "HR")
G.add_edge("Arun", "IT")
G.add_edge("Vijay", "Finance")

# Display Graph Information

print("All Nodes:")
print(G.nodes(data=True))
print("\nAll Relationships:")
print(G.edges())
print("\nEmployees in IT:")
for employee in G.predecessors("IT"):
    print(employee)