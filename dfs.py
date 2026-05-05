def run_dfs(graph, start_node):
    """
    Runs DFS and returns step-by-step visualization data.
    """
    steps = []
    
    if start_node < 0 or start_node >= graph.num_vertices:
        return [{
            "type": "error",
            "description": f"Đỉnh bắt đầu {start_node} không hợp lệ",
            "highlights": {"nodes": [], "edges": []}
        }]
    
    # T3: Use discovered set to avoid duplicate pushes
    discovered = {start_node}
    stack = [start_node]
    
    steps.append({
        "type": "initialization",
        "description": f"Khởi tạo ngăn xếp DFS với đỉnh {start_node}",
        "highlights": {"nodes": [start_node], "edges": []},
        "stack": list(stack)
    })
    
    visited = set()

    while stack:
        u = stack.pop()
        
        # Mark visited when popped/processed
        visited.add(u)

        steps.append({
            "type": "visit_node",
            "description": f"Duyệt đỉnh {u}",
            "highlights": {"nodes": [u], "edges": []},
            "current_node": u
        })
        
        # Standard: reverse neighbors for stack to pop in asc order
        neighbors = sorted([v for v, w in graph.adj_list[u]], reverse=True)
        
        for v in neighbors:
            steps.append({
                    "type": "check_neighbor",
                    "description": f"Kiểm tra đỉnh kề {v} của {u}",
                    "highlights": {"nodes": [u, v], "edges": [(u, v)]}
            })
            
            if v not in discovered:
                 discovered.add(v)
                 stack.append(v)
                 steps.append({
                    "type": "add_to_stack",
                    "description": f"Thêm {v} vào ngăn xếp",
                    "highlights": {"nodes": [v], "edges": [(u, v)]},
                    "stack": list(stack)
                })
            else:
                 steps.append({
                    "type": "skip_neighbor",
                    "description": f"Đỉnh {v} đã được phát hiện. Bỏ qua.",
                    "highlights": {"nodes": [v], "edges": [(u, v)]}
                })

    return steps
