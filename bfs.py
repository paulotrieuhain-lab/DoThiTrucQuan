from collections import deque

def run_bfs(graph, start_node):
    """
    Runs BFS and returns step-by-step visualization data.
    """
    steps = []
    
    if start_node < 0 or start_node >= graph.num_vertices:
        return [{
            "type": "error",
            "description": f"Đỉnh bắt đầu {start_node} không hợp lệ",
            "highlights": {"nodes": [], "edges": []}
        }]
    
    visited = set()
    queue = deque([start_node])
    visited.add(start_node)
    
    steps.append({
        "type": "initialization",
        "description": f"Khởi tạo BFS hàng đợi với đỉnh {start_node}",
        "highlights": {"nodes": [start_node], "edges": []},
        "queue": list(queue)
    })

    while queue:
        u = queue.popleft()
        
        steps.append({
            "type": "visit_node",
            "description": f"Duyệt đỉnh {u}",
            "highlights": {"nodes": [u], "edges": []},
            "current_node": u
        })
        
        # Determine neighbors. For undirected, we use adjacency list directly. 
        # Adjacency list contains (v, w) tuples.
        neighbors = sorted([v for v, w in graph.adj_list[u]]) # Process in order for consistency
        
        for v in neighbors:
            steps.append({
                    "type": "check_neighbor",
                    "description": f"Kiểm tra đỉnh kề {v} của {u}",
                    "highlights": {"nodes": [u, v], "edges": [(u, v)]}
            })
            
            if v not in visited:
                visited.add(v)
                queue.append(v)
                steps.append({
                    "type": "add_to_queue",
                    "description": f"Thêm {v} vào hàng đợi",
                    "highlights": {"nodes": [v], "edges": [(u, v)]}, # Highlight edge used to discover
                    "queue": list(queue)
                })

    return steps
