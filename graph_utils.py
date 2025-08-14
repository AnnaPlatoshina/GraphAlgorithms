from directed_graph import DirectedGraph  # Добавьте этот импорт в начале файла


def adjacency_matrix_to_list(matrix, vertices):
    """Преобразует матрицу смежности в список смежности"""
    adjacency_list = {}
    for i, row in enumerate(matrix):
        adjacency_list[vertices[i]] = []
        for j, weight in enumerate(row):
            if weight != 0:
                adjacency_list[vertices[i]].append((vertices[j], weight))
    return adjacency_list


def adjacency_list_to_matrix(adjacency_list):
    """Преобразует список смежности в матрицу смежности"""
    vertices = sorted(adjacency_list.keys())
    size = len(vertices)
    index = {v: i for i, v in enumerate(vertices)}
    matrix = [[0] * size for _ in range(size)]

    for from_vertex in adjacency_list:
        for to_vertex, weight in adjacency_list[from_vertex]:
            matrix[index[from_vertex]][index[to_vertex]] = weight
    return matrix, vertices


def create_graph_from_edges(edges, directed=True):
    """Создает граф из списка ребер"""
    graph = DirectedGraph() if directed else DirectedGraph()  # Для неориентированного можно модифицировать

    for edge in edges:
        if len(edge) == 2:
            from_vertex, to_vertex = edge
            weight = 1
        else:
            from_vertex, to_vertex, weight = edge
        graph.add_edge(from_vertex, to_vertex, weight)

    return graph