from collections import deque

def run_maxflow(graph, s, t):
    """
    Runs Ford-Fulkerson algorithm (using BFS - Edmonds-Karp).
    Returns steps.
    """
    steps = []
    
    if s < 0 or s >= graph.num_vertices or t < 0 or t >= graph.num_vertices:
        return [{"type": "error", "description": "Invalid start or end node", "highlights": {"nodes": [], "edges": []}}]
        
    # Capacity matrix (or adj list with capacities)
    # Graph edges provided are capacities.
    capacity = [[0] * graph.num_vertices for _ in range(graph.num_vertices)]
    for u, v, w in graph.edges_with_weights:
        # Check for negative capacity if needed, but MaxFlow usually implies non-negative.
        capacity[u][v] += w # Support parallel edges
        if not graph.is_directed:
             capacity[v][u] += w 
    
    # Keep copy for flow calculation
    original_capacity = [row[:] for row in capacity]
    
    max_flow = 0
    parent = [-1] * graph.num_vertices
    
    steps.append({
        "type": "initialization",
        "description": f"Khởi tạo Ford-Fulkerson. Nguồn: {s}, Đích: {t}.",
        "highlights": {"nodes": [s, t], "edges": []}
    })
    
    while True:
        # Run BFS to find augmenting path
        parent = [-1] * graph.num_vertices
        queue = deque([s])
        parent[s] = s
        
        path_found = False
        while queue:
            u = queue.popleft()
            for v in range(graph.num_vertices):
                if parent[v] == -1 and capacity[u][v] > 0:
                    parent[v] = u
                    queue.append(v)
                    if v == t:
                        path_found = True
                        break
            if path_found:
                break
                
        if not path_found:
            steps.append({
                "type": "termination",
                "description": f"Không còn đường tăng luồng. Luồng cực đại: {max_flow}.",
                "highlights": {"nodes": [], "edges": []},
                "max_flow": max_flow
            })
            break
            
        # Reconstruct path and find bottleneck
        path_capacity = float('inf')
        curr = t
        path_edges = []
        path_nodes = []
        while curr != s:
            prev = parent[curr]
            path_capacity = min(path_capacity, capacity[prev][curr])
            path_edges.append((prev, curr))
            path_nodes.append(curr)
            curr = prev
        path_nodes.append(s)
        path_nodes.reverse()
        
        steps.append({
            "type": "augmenting_path",
            "description": f"Tìm thấy đường tăng luồng: {path_nodes} với khả năng thông qua {path_capacity}",
            "highlights": {"nodes": path_nodes, "edges": path_edges},
            "path_flow": path_capacity
        })
        
        # Update residual capacities
        curr = t
        while curr != s:
            prev = parent[curr]
            capacity[prev][curr] -= path_capacity
            capacity[curr][prev] += path_capacity
            curr = prev
            
        max_flow += path_capacity
        
        steps.append({
            "type": "update_residual",
            "description": f"Cập nhật đồ thị thặng dư. Luồng hiện tại: {max_flow}",
            "highlights": {}, 
            "current_flow": max_flow
        })

    # Calculate final flow on edges
    flow_edges = []
    edges_highlights = []
    for u in range(graph.num_vertices):
        for v in range(graph.num_vertices):
            if graph.is_directed:
                # Flow = Original - Residual
                f = original_capacity[u][v] - capacity[u][v]
                if f > 0:
                    flow_edges.append((u, v, f))
                    edges_highlights.append((u, v))
            else:
                 pass # Logic simplifies for directed visualization usually

    steps.append({
        "type": "finished",
        "description": f"Hoàn thành Ford-Fulkerson. Tổng luồng cực đại: {max_flow}",
        "highlights": {"nodes": [s, t], "edges": edges_highlights},
        "max_flow": max_flow,
        "flow_edges": flow_edges
    })
    return steps
