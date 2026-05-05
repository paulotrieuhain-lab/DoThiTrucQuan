from collections import deque

def run_bipartite_check(graph):
    """
    Runs BFS Coloring to check if graph is bipartite.
    Returns steps.
    """
    steps = []
    
    # Colors: 0: uncolored, 1: red, -1: blue
    colors = {i: 0 for i in range(graph.num_vertices)}
    
    steps.append({
        "type": "initialization",
        "description": "Khởi tạo tất cả các đỉnh chưa tô màu.",
        "highlights": {"nodes": [], "edges": []}
    })
    
    is_bipartite = True
    
    # We need to handle disconnected components
    for start_node in range(graph.num_vertices):
        if colors[start_node] != 0:
            continue
            
        colors[start_node] = 1
        queue = deque([start_node])
        
        steps.append({
            "type": "coloring",
            "description": f"Bắt đầu tô màu thành phần liên thông từ đỉnh {start_node} với Màu 1 (Đỏ)",
            "highlights": {"nodes": [start_node], "edges": []},
            "color": {start_node: 1} # Front-end needs to handle color map in highlights or separate field
        })
        
        while queue:
            u = queue.popleft()
            
            steps.append({
                "type": "visit_node",
                "description": f"Xử lý đỉnh {u} (Màu {'Đỏ' if colors[u] == 1 else 'Xanh'})",
                "highlights": {"nodes": [u], "edges": []},
                "current_node": u
            })
            
            neighbors = [v for v, w in graph.adj_list[u]]
            
            for v in neighbors:
                steps.append({
                    "type": "check_neighbor",
                    "description": f"Kiểm tra đỉnh kề {v} của {u}",
                    "highlights": {"nodes": [u, v], "edges": [(u, v)]}
                })
                
                if colors[v] == 0:
                    colors[v] = -colors[u] # Assign opposite color
                    queue.append(v)
                    steps.append({
                        "type": "coloring",
                        "description": f"Tô màu đỉnh {v} thành Màu {'Đỏ' if colors[v] == 1 else 'Xanh'}",
                        "highlights": {"nodes": [v], "edges": [(u, v)]},
                        "color": {v: colors[v]}
                    })
                elif colors[v] == colors[u]:
                    is_bipartite = False
                    steps.append({
                        "type": "conflict",
                        "description": f"Phát hiện xung đột! Đỉnh kề {v} có cùng màu với {u}.",
                        "highlights": {"nodes": [u, v], "edges": [(u, v)]}, # Maybe highlight edge in red?
                        "conflict_nodes": [u, v]
                    })
                    steps.append({
                        "type": "finished",
                        "description": "Đồ thị KHÔNG PHẢI là đồ thị hai phía (Non-Bipartite).",
                        "highlights": {"nodes": [u, v], "edges": [(u, v)]},
                        "result": False
                    })
                    return steps

    steps.append({
        "type": "finished",
        "description": "Đồ thị là đồ thị hai phía (Bipartite)!",
        "highlights": {},
        "result": True
    })
    return steps
