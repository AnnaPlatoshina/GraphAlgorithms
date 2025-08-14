from collections import deque, defaultdict


class DirectedGraph:
    def __init__(self):
        self.adjacency_list = {}
        self.vertices = set()

    def add_vertex(self, vertex):
        """Добавляет вершину в граф"""
        if vertex not in self.vertices:
            self.vertices.add(vertex)
            self.adjacency_list[vertex] = []

    def add_edge(self, from_vertex, to_vertex, weight=1):
        """Добавляет направленное ребро в граф"""
        self.add_vertex(from_vertex)
        self.add_vertex(to_vertex)
        self.adjacency_list[from_vertex].append((to_vertex, weight))

    def bfs(self, start_vertex):
        """Обход графа в ширину (BFS)"""
        visited = set()
        queue = deque([start_vertex])
        result = []

        while queue:
            vertex = queue.popleft()
            if vertex not in visited:
                visited.add(vertex)
                result.append(vertex)
                for neighbor, _ in self.adjacency_list.get(vertex, []):
                    if neighbor not in visited:
                        queue.append(neighbor)
        return result

    def to_adjacency_matrix(self):
        """Преобразует граф в матрицу смежности"""
        vertices = sorted(self.vertices)
        size = len(vertices)
        index = {v: i for i, v in enumerate(vertices)}
        matrix = [[0] * size for _ in range(size)]

        for from_vertex in self.adjacency_list:
            for to_vertex, weight in self.adjacency_list[from_vertex]:
                matrix[index[from_vertex]][index[to_vertex]] = weight
        return matrix, vertices

    def dijkstra(self, start_vertex):
        """Алгоритм Дейкстры для поиска кратчайших путей"""
        import heapq

        distances = {vertex: float('infinity') for vertex in self.vertices}
        distances[start_vertex] = 0
        priority_queue = [(0, start_vertex)]

        while priority_queue:
            current_distance, current_vertex = heapq.heappop(priority_queue)

            if current_distance > distances[current_vertex]:
                continue

            for neighbor, weight in self.adjacency_list.get(current_vertex, []):
                distance = current_distance + weight

                if distance < distances[neighbor]:
                    distances[neighbor] = distance
                    heapq.heappush(priority_queue, (distance, neighbor))

        return distances