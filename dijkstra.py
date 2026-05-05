import heapq

def run_dijkstra(graph, start_node, end_node):
    """
    Runs Dijkstra's algorithm and returns step-by-step visualization data.
    """
    steps = []
    
    # Validation
    # Validation
    if start_node < 0 or start_node >= graph.num_vertices:
        return [{
            "type": "error",
            "description": f"Đỉnh bắt đầu {start_node} không hợp lệ",
            "highlights": {"nodes": [], "edges": []}
        }]

    if end_node < 0 or end_node >= graph.num_vertices:
         return [{
            "type": "error",
            "description": f"Đỉnh đích {end_node} không hợp lệ",
            "highlights": {"nodes": [], "edges": []}
        }]

    # Check for negative weights
    for u, v, w in graph.edges_with_weights:
        if w < 0:
             return [{
                "type": "error",
                "description": "Thuật toán Dijkstra không hỗ trợ cạnh có trọng số âm",
                "highlights": {"nodes": [], "edges": [(u, v)]}
            }]

    INF = 999999999 # Use strict integer for JSON compatibility
    distances = {node: INF for node in range(graph.num_vertices)}
    distances[start_node] = 0
    pq = [(0, start_node)]
    previous = {node: None for node in range(graph.num_vertices)}
    visited = set()

    steps.append({
        "type": "initialization",
        "description": f"Khởi tạo khoảng cách. Đỉnh bắt đầu {start_node} = 0, các đỉnh khác = vô cực.",
        "highlights": {"nodes": [start_node], "edges": []},
        "distances": distances.copy()
    })

    while pq:
        current_dist, u = heapq.heappop(pq)

        if u in visited:
            continue
        visited.add(u)

        steps.append({
            "type": "visit_node",
            "description": f"Duyệt đỉnh {u} với khoảng cách hiện tại {current_dist}",
            "highlights": {"nodes": [u], "edges": []},
            "current_node": u
        })

        if u == end_node:
            steps.append({
                "type": "target_reached",
                "description": f"Đã đến đích {end_node}!",
                "highlights": {"nodes": [u], "edges": []}
            })
            break

        for v, weight in graph.adj_list[u]:
            if v not in visited:
                new_dist = current_dist + weight
                
                steps.append({
                    "type": "check_neighbor",
                    "description": f"Kiểm tra đỉnh kề {v} của {u}. K/c mới = {new_dist}, K/c cũ = {distances[v]}",
                    "highlights": {"nodes": [u, v], "edges": [(u, v)]} # Highlight edge being checked
                })

                if new_dist < distances[v]:
                    distances[v] = new_dist
                    previous[v] = u
                    heapq.heappush(pq, (new_dist, v))
                    steps.append({
                        "type": "update_distance",
                        "description": f"Cập nhật khoảng cách cho {v} thành {new_dist}",
                        "highlights": {"nodes": [v], "edges": [(u, v)]}, # Highlight edge used for update
                        "distances": distances.copy()
                    })

    # Reconstruct path
    if distances[end_node] != INF:
        curr = end_node
        path = []
        while curr is not None:
            path.append(curr)
            curr = previous[curr]
        path.reverse()
        
        steps.append({
            "type": "finished",
            "description": f"Tìm thấy đường đi ngắn nhất: {path} với tổng chi phí {distances[end_node]}",
            "highlights": {"nodes": path, "edges": [(path[i], path[i+1]) for i in range(len(path)-1)]},
            "path": path,
            "total_cost": distances[end_node]
        })
    else:
         steps.append({
            "type": "finished",
            "description": f"Không tìm thấy đường đi từ {start_node} đến {end_node}",
            "highlights": {},
            "path": [],
            "total_cost": -1
        })

    return steps
