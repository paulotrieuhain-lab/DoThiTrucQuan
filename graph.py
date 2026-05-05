import json

class Graph:
    def __init__(self, num_vertices, is_directed=False):
        self.num_vertices = num_vertices
        self.is_directed = is_directed
        self.adj_list = {i: [] for i in range(num_vertices)}
        self.edges = []
        self.edges_with_weights = []

    def add_edge(self, u, v, w=1):
        if u < 0 or u >= self.num_vertices or v < 0 or v >= self.num_vertices:
            raise ValueError(f"Vertex index out of bounds: {u}, {v}")
        
        self.edges.append((u, v))
        self.edges_with_weights.append((u, v, w))
        self.adj_list[u].append((v, w))
        
        if not self.is_directed:
            self.edges.append((v, u)) # For undirected, we might track both ways in edge list for some algos, or just canonize
            self.adj_list[v].append((u, w))

    def to_adjacency_matrix(self):
        matrix = [[0] * self.num_vertices for _ in range(self.num_vertices)]
        for u in self.adj_list:
            for v, w in self.adj_list[u]:
                matrix[u][v] = w
        return matrix

    def to_dict(self):
        return {
            "num_vertices": self.num_vertices,
            "is_directed": self.is_directed,
            "adj_list": self.adj_list,
            "edges": self.edges_with_weights
        }


import re

def parse_graph_input(data):
    """
    Parses input data from frontend.
    Expected data format:
    {
        "num_vertices": int,
        "is_directed": bool,
        "edges": "0 1 5\n1 2 3" (string)
    }
    """
    try:
        try:
            num_vertices = int(data.get('num_vertices', 0))
        except (ValueError, TypeError):
            print("Error: Invalid num_vertices input")
            return None

        if num_vertices <= 0:
            print("Error: num_vertices must be > 0")
            return None

        is_directed = data.get('is_directed', False)
        edge_text = data.get('edges', '').strip()
        
        graph = Graph(num_vertices, is_directed)
        
        if edge_text:
            # print(f"DEBUG: Parsing edge text: {repr(edge_text)}") # Disabled debug spam
            for line in edge_text.splitlines():
                # Remove comments and whitespace
                line = line.split('#')[0].strip()
                if not line:
                    continue

                # Replace commas with spaces to handle "0,1,5" format
                clean_line = line.replace(',', ' ')
                parts = clean_line.split()
                
                if len(parts) >= 2:
                    try:
                        u = int(parts[0])
                        v = int(parts[1])
                        w = int(parts[2]) if len(parts) > 2 else 1
                        
                        # Validate vertices range
                        if 0 <= u < num_vertices and 0 <= v < num_vertices:
                            graph.add_edge(u, v, w)
                            # print(f"DEBUG: Added edge {u}-{v} w={w}")
                        else:
                            # Silently skip out-of-bound edges or log only on high debug levels
                            pass 
                    except ValueError:
                        # Skip malformed lines (non-integer indices)
                        continue
        
        # print(f"DEBUG: Graph parsed. Edges: {len(graph.edges_with_weights)}")
        return graph
    except Exception as e:
        print(f"Error parsing graph: {e}")
        return None
