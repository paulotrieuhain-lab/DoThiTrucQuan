import copy

def run_fleury(graph, start_node=0):
    """
    Implements Hierholzer's Algorithm for finding Eulerian Path/Circuit.
    (Kept name run_fleury for compatibility with frontend/app.py)
    """
    steps = []
    
    # 1. Validation: Check degrees
    degrees = {i: len(graph.adj_list[i]) for i in range(graph.num_vertices)}
    
    if graph.is_directed:
        # For directed: in-degree must equal out-degree (for circuit)
        # Or start has out = in + 1, end has in = out + 1 (for path)
        in_degrees = {i: 0 for i in range(graph.num_vertices)}
        for u in graph.adj_list:
            for v, w in graph.adj_list[u]:
                in_degrees[v] += 1
        
        start_nodes = []
        end_nodes = []
        balanced_nodes = 0
        
        for i in range(graph.num_vertices):
            out_d = degrees[i]
            in_d = in_degrees[i]
            if out_d == in_d:
                balanced_nodes += 1
            elif out_d == in_d + 1:
                start_nodes.append(i)
            elif in_d == out_d + 1:
                end_nodes.append(i)
            else:
                return [{
                    "type": "error",
                    "description": f"Đỉnh {i} có bậc vào ({in_d}) và ra ({out_d}) chênh lệch > 1. Không có chu trình/đường Euler.",
                    "highlights": {"nodes": [i], "edges": []}
                }]
        
        is_circuit = (balanced_nodes == graph.num_vertices)
        is_path = (len(start_nodes) == 1 and len(end_nodes) == 1 and balanced_nodes == graph.num_vertices - 2)
        
        if not (is_circuit or is_path):
             return [{
                    "type": "error",
                    "description": "Đồ thị có hướng không thỏa mãn điều kiện Euler (bậc vào/ra).",
                    "highlights": {"nodes": [], "edges": []}
                }]
                
        if is_path:
            start_node = start_nodes[0] # Force start at valid node
            
    else:
        # Undirected: All even degree (circuit) or exactly 2 odd degree (path)
        odd_degree_nodes = [i for i, d in degrees.items() if d % 2 != 0]
        
        if len(odd_degree_nodes) == 0:
            is_circuit = True
        elif len(odd_degree_nodes) == 2:
            is_circuit = False
            start_node = odd_degree_nodes[0] # Must start at odd
        else:
             return [{
                    "type": "error",
                    "description": f"Đồ thị có {len(odd_degree_nodes)} đỉnh bậc lẻ. Không có chu trình/đường Euler.",
                    "highlights": {"nodes": odd_degree_nodes, "edges": []}
                }]

    # 2. Hierholzer's Algorithm
    
    # Adjacency list copy (multigraph support)
    adj = {}
    for u in range(graph.num_vertices):
        adj[u] = []
        for v, w in graph.adj_list[u]:
            adj[u].append(v)
            
    stack = [start_node]
    circuit = []
    
    steps.append({
        "type": "initialization",
        "description": f"Bắt đầu Hierholzer tại đỉnh {start_node}. {'Tìm Chu trình' if is_circuit else 'Tìm Đường'}.",
        "highlights": {"nodes": [start_node], "edges": []},
        "stack": list(stack)
    })
    
    while stack:
        u = stack[-1]
        
        if adj[u]:
            v = adj[u][0]
            
            # Remove edge
            adj[u].remove(v)
            if not graph.is_directed:
                if u in adj[v]:
                    adj[v].remove(u)
            
            stack.append(v)
            
            steps.append({
                "type": "traverse_edge",
                "description": f"Đi từ {u} -> {v}",
                "highlights": {"nodes": [u, v], "edges": [(u,v)]},
                "stack": list(stack)
            })
        else:
            circuit.append(stack.pop())
            steps.append({
                "type": "backtrack",
                "description": f"Hết cạnh từ {u}, thêm vào mạch kết quả và quay lui.",
                "highlights": {"nodes": [u], "edges": []},
                "circuit": circuit[:],
                "stack": list(stack)
            })
            
    circuit.reverse()
    
    steps.append({
        "type": "finished",
        "description": f"Hoàn thành Euler. Kết quả: {circuit}",
        "highlights": {"nodes": circuit, "edges": []},
        "path": circuit
    })
    
    return steps
