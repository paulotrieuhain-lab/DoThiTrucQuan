import heapq

def run_prim(graph, start_node=0):
    steps = []
    
    if graph.num_vertices == 0:
        return steps
        
    visited = set()
    mst_edges = []
    
    # Validation
    if start_node < 0 or start_node >= graph.num_vertices:
         return [{
            "type": "error",
            "description": f"Đỉnh bắt đầu {start_node} không hợp lệ",
            "highlights": {"nodes": [], "edges": []}
        }]

    # We need to loop until all nodes are visited to handle disconnected components (Forest check)
    # But usually Prim is for detailed single component step-by-step.
    # We will prioritize start_node component, then process others if requirement says "Minimum Spanning Forest".
    
    nodes_to_process = [start_node] + [n for n in range(graph.num_vertices) if n != start_node]
    
    for current_start in nodes_to_process:
        if current_start in visited:
            continue
            
        visited.add(current_start)
        pq = []
        
        # Add initial edges
        for v, w in graph.adj_list[current_start]:
            heapq.heappush(pq, (w, current_start, v))
            
        steps.append({
            "type": "initialization",
            "description": f"Bắt đầu thuật toán Prim tại đỉnh {current_start} (Thành phần mới)",
            "highlights": {"nodes": [current_start], "edges": []}
        })
        
        while pq:
            w, u, v = heapq.heappop(pq)
            
            steps.append({
                "type": "check_edge",
                "description": f"Kiểm tra cạnh ({u}, {v}) với trọng số {w}",
                "highlights": {"nodes": [], "edges": [(u, v)]}
            })
            
            if v in visited:
                steps.append({
                    "type": "reject_edge",
                    "description": f"Đỉnh {v} đã được thăm. Bỏ qua cạnh ({u}, {v}).",
                    "highlights": {"nodes": [], "edges": []} 
                })
                continue
                
            visited.add(v)
            mst_edges.append((u, v, w))
            
            steps.append({
                "type": "add_mst_edge",
                "description": f"Thêm cạnh ({u}, {v}) vào cây khung.",
                "highlights": {"nodes": [v], "edges": [(u, v)]},
                "mst_edges": mst_edges[:]
            })
            
            for next_v, next_w in graph.adj_list[v]:
                if next_v not in visited:
                    heapq.heappush(pq, (next_w, v, next_v))

    steps.append({
        "type": "finished",
        "description": f"Hoàn thành Prim (Rừng cây khung nhỏ nhất). Tổng trọng số: {sum(w for u, v, w in mst_edges)}",
        "highlights": {"nodes": list(visited), "edges": [(u, v) for u, v, w in mst_edges]},
        "mst_edges": mst_edges
    })
    return steps

def run_kruskal(graph):
    steps = []
    
    edges_sorted = sorted(graph.edges_with_weights, key=lambda x: x[2])
    
    steps.append({
        "type": "sorting",
        "description": "Sắp xếp tất cả các cạnh theo trọng số tăng dần",
        "highlights":  {},
        "sorted_edges": edges_sorted
    })
    
    parent = {i: i for i in range(graph.num_vertices)}
    def find(i):
        if parent[i] == i:
            return i
        parent[i] = find(parent[i])
        return parent[i]
        
    def union(i, j):
        root_i = find(i)
        root_j = find(j)
        if root_i != root_j:
            parent[root_i] = root_j
            return True
        return False
        
    mst_edges = []
    
    for u, v, w in edges_sorted:
        steps.append({
            "type": "check_edge",
            "description": f"Xét cạnh ({u}, {v}) với trọng số {w}",
            "highlights": {"edges": [(u, v)]}
        })
        
        if union(u, v):
            mst_edges.append((u, v, w))
            steps.append({
                "type": "add_mst_edge",
                "description": f"Hai thành phần chưa nối. Thêm cạnh ({u}, {v}) vào cây khung.",
                "highlights": {"edges": [(u, v)]},
                "mst_edges": mst_edges[:]
            })
        else:
             steps.append({
                "type": "reject_edge",
                "description": f"Đỉnh {u} và {v} đã nối với nhau. Bỏ qua cạnh.",
                 "highlights": {"edges": [(u, v)]} # maybe red color
            })
            
    steps.append({
        "type": "finished",
        "description": f"Hoàn thành Kruskal. Tổng trọng số: {sum(w for u, v, w in mst_edges)}",
        "highlights": {"edges": [(u, v) for u, v, w in mst_edges], "nodes": list(range(graph.num_vertices))},
        "mst_edges": mst_edges
    })
    return steps
