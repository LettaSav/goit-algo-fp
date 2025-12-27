import uuid
import networkx as nx
import matplotlib.pyplot as plt
from collections import deque
import matplotlib.colors as mcolors

# Convert RGB tuple  to hex string 
def rgb_to_hex(rgb):
    return '#{:02x}{:02x}{:02x}'.format(
        int(rgb[0] * 255),
        int(rgb[1] * 255),
        int(rgb[2] * 255)
    )

# Generate n hex colors from dark to light for a base color
def get_hex_shades(base_color, n=10, dark_factor=0.2, light_factor=0.0):
    if n <= 0:
        return []
    r, g, b = mcolors.to_rgb(base_color)
    shades = []
    for i in range(n):
        t = i / max(1, n - 1)  # 0 → 1
        # Dark end: scale toward black
        dr, dg, db = r * dark_factor, g * dark_factor, b * dark_factor
        # Light end: blend toward white
        lr = r + (1 - r) * light_factor
        lg = g + (1 - g) * light_factor
        lb = b + (1 - b) * light_factor
        # Interpolate
        fr = dr + t * (lr - dr)
        fg = dg + t * (lg - dg)
        fb = db + t * (lb - db)
        shades.append(rgb_to_hex((fr, fg, fb)))
    return shades

class Node:
    def __init__(self, key, color="#ADD8E6"):
        self.left = None
        self.right = None
        self.val = key
        self.color = color
        self.id = str(uuid.uuid4())

# Global registry to access nodes by ID
node_registry = {}

def register_node(node):
    if node:
        node_registry[node.id] = node
        register_node(node.left)
        register_node(node.right)

# Compute positions once using the same logic as original add_edges
def compute_positions(node, pos, x=0, y=0, layer=1):
    if node is not None:
        pos[node.id] = (x, y)
        if node.left:
            compute_positions(node.left, pos, x - 1 / 2 ** layer, y - 1, layer + 1)
        if node.right:
            compute_positions(node.right, pos, x + 1 / 2 ** layer, y - 1, layer + 1)

# Add edges and nodes to graph (for drawing structure only)
def add_edges_to_graph(graph, node):
    if node is not None:
        graph.add_node(node.id, color=node.color, label=node.val)
        if node.left:
            graph.add_edge(node.id, node.left.id)
            add_edges_to_graph(graph, node.left)
        if node.right:
            graph.add_edge(node.id, node.right.id)
            add_edges_to_graph(graph, node.right)

# Draw current state of the tree
def draw_tree(root, pos, title=""):
    G = nx.DiGraph()
    add_edges_to_graph(G, root)
    colors = [node_registry[nid].color for nid in G.nodes()]
    labels = {nid: node_registry[nid].val for nid in G.nodes()}
    
    plt.clf()
    plt.title(title, fontsize=14)
    nx.draw(G, pos=pos, labels=labels, arrows=False, node_size=2500, node_color=colors)
    plt.pause(1.2)

# DFS using stack 
def dfs_iterative(root, pos):
    if not root:
        return
    stack = [root]
    visited = set()
    order = 0
    total = len(node_registry)
    shades = get_hex_shades("darkred", n=total, dark_factor=0.3, light_factor=0.4)

    while stack:
        node = stack.pop()
        if node.id in visited:
            continue
        visited.add(node.id)
        node.color = shades[order]
        order += 1
        draw_tree(root, pos, "DFS")
        # Push right first, then left → so left is visited first
        if node.right:
            stack.append(node.right)
        if node.left:
            stack.append(node.left)

# BFS using queue
def bfs_iterative(root, pos):
    if not root:
        return
    queue = deque([root])
    visited = set()
    order = 0
    total = len(node_registry)
    shades = get_hex_shades("forestgreen", n=total, dark_factor=0.2, light_factor=0.4)

    while queue:
        node = queue.popleft()
        if node.id in visited:
            continue
        visited.add(node.id)
        node.color = shades[order]
        order += 1
        draw_tree(root, pos, "BFS)")
        # Enqueue left first, then right → standard left-to-right level order
        if node.left:
            queue.append(node.left)
        if node.right:
            queue.append(node.right)

# Main
if __name__ == "__main__":
    # Build the same tree as in previous tasks
    root = Node(0)
    root.left = Node(4)
    root.left.left = Node(5)
    root.left.right = Node(10)
    root.right = Node(1)
    root.right.left = Node(3)

    # Register all nodes
    node_registry.clear()
    register_node(root)

    # Compute positions once
    pos = {}
    compute_positions(root, pos)

    # Reset all colors to default
    for node in node_registry.values():
        node.color = "#ADD8E6"  # light blue

    # Set up plot
    plt.ion()
    plt.figure(figsize=(10, 6))

    # Run DFS
    dfs_iterative(root, pos)

    # Reset colors for BFS
    for node in node_registry.values():
        node.color = "#ADD8E6"

    # Run BFS
    bfs_iterative(root, pos)
