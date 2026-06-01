from collections import deque

def find_bfs_path(graph, start, end):
    """
    Encontra o caminho mais curto entre start e end usando Busca em Largura (BFS).
    """

    if start == end:
        return [start]

    path_queue = deque([[start]])

    visited = set()
    visited.add(start)

    while path_queue:
        current_path = path_queue.popleft()
        last_vertex = current_path[-1]

        for neighbor in graph.get(last_vertex, []):
            if neighbor not in visited:
                new_path = list(current_path)
                new_path.append(neighbor)

                if neighbor == end:
                    return new_path

                visited.add(neighbor)
                path_queue.append(new_path)

    return None

maze = {
    1: [2], 2: [3, 4, 19], 3: [5, 6, 7], 4: [8, 9, 10], 5: [3],
    6: [3], 7: [3, 11, 12, 13], 8: [4], 9: [14, 15, 16, 17],
    10: [4, 18, 19], 11: [7], 12: [7, 20, 21], 13: [7, 22, 23, 24],
    14: [9], 15: [9], 16: [9], 17: [9], 18: [10], 19: [2, 10, 25, 27],
    20: [12], 21: [12, 26, 27], 22: [13], 23: [13, 28], 24: [13, 29, 28],
    25: [19], 26: [21], 27: [19, 21, 30, 31], 28: [23, 24, 32],
    29: [24], 30: [27, 33], 31: [27, 30, 34], 32: [28], 33: [30],
    34: [31, 35, 36], 35: [34], 36: [34, 37, 40], 37: [36, 38, 39],
    38: [37], 39: [37], 40: [36]
}

start_node = 1
end_node = 40

found_path = find_bfs_path(maze, start_node, end_node)

if found_path:
    print(f"Caminho encontrado de {start_node} para {end_node}: {found_path}")
else:
    print(f"Não foi possível encontrar um caminho entre {start_node} e {end_node}.")