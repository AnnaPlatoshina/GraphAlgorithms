from directed_graph import DirectedGraph
from graph_utils import create_graph_from_edges


def main():
    # Пример использования
    edges = [
        ('A', 'B', 5),
        ('A', 'C', 3),
        ('B', 'D', 2),
        ('C', 'D', 7),
        ('D', 'E', 1),
        ('E', 'F', 4),
        ('F', 'A', 2)
    ]

    # Создание графа
    graph = create_graph_from_edges(edges)

    # Добавление дополнительных вершин и ребер
    graph.add_vertex('G')
    graph.add_edge('E', 'G', 6)

    # Тестирование BFS
    print("BFS обход начиная с 'A':", graph.bfs('A'))

    # Матрица смежности
    matrix, vertices = graph.to_adjacency_matrix()
    print("\nМатрица смежности:")
    print("   ", " ".join(vertices))
    for i, row in enumerate(matrix):
        print(vertices[i], ":", " ".join(map(str, row)))

    # Алгоритм Дейкстры
    print("\nКратчайшие пути от 'A':")
    distances = graph.dijkstra('A')
    for vertex, distance in distances.items():
        print(f"До {vertex}: {distance}")


if __name__ == "__main__":
    main()