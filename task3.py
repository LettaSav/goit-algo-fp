import pandas as pd
import networkx as nx
import matplotlib.pyplot as plt
import heapq

# Real routes between major global hubs
routes_data = [
    ("JFK", "LHR", 310),
    ("JFK", "LAX", 280),
    ("LHR", "CDG", 210),
    ("LHR", "DXB", 450),
    ("CDG", "FRA", 290),
    ("FRA", "IST", 180),
    ("IST", "DXB", 190),
    ("DXB", "SIN", 520),
    ("SIN", "NRT", 330),
    ("NRT", "LAX", 550),
    ("LAX", "SYD", 750),
    ("SYD", "SIN", 630),
    ("JFK", "MIA", 110),
    ("MIA", "GRU", 420),
    ("GRU", "EZE", 190),
    ("CDG", "FCO", 680),
    ("FRA", "AMS", 230),
    ("AMS", "LHR", 200)
]

# Load into pandas DataFrame
routes_df = pd.DataFrame(routes_data, columns=["Origin", "Destination", "Weight"])


def dijkstra(G, start_vertex):
    distances = {v: float('inf') for v in G.nodes()}
    distances[start_vertex] = 0
    pq = [(0, start_vertex)]
    visited = set()

    while pq:
        dist, node = heapq.heappop(pq)
        if node in visited:
            continue
        visited.add(node)
        for neighbor, edge in G[node].items():
            w = edge['weight']
            new_dist = dist + w
            if new_dist < distances[neighbor]:
                distances[neighbor] = new_dist
                heapq.heappush(pq, (new_dist, neighbor))
    return distances

#Graph construction
G = nx.DiGraph()
for _, row  in routes_df.iterrows():
    G.add_edge(row["Origin"], row["Destination"], weight=row["Weight"])
start_vertex = "JFK"

# Compute shortest paths
shortest_path = dijkstra(G,start_vertex)

#=====Results Output=====#
print(f"\n🛫 Shortest Distances from {start_vertex}")
print("-" * 35)
print(f"{'Destination':<12} | {'Distance'}")
print("-" * 35)
for dest in sorted(shortest_path.keys()):
    print(f"{dest:<12} | {shortest_path[dest]}")
print(f"Total number of paths found: {len(shortest_path)}")

options = {
    "node_color": "violet",
    "edge_color": "lightblue",
    "node_size": 500,
    "width": 3,
    "with_labels": True,
    "font_color": "darkviolet",
    "font_size": 8,
    "font_weight": "bold"
}

# Visualization
pos = nx.kamada_kawai_layout(G, weight='weight', scale=2)
nx.draw(G, pos, **options)
nx.draw_networkx_edge_labels(G, pos, edge_labels=nx.get_edge_attributes(G, 'weight'),font_size=6, font_color='darkviolet')
plt.show()
