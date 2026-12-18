
graph = {
    'A': ['B', 'C'],
    'B': ['A', 'D', 'E'],
    'C': ['A', 'F'],
    'D': ['B'],
    'E': ['B'],
    'F': ['C']
}

def dfs(graph, node, visited):
    if node not in visited:
        visited.add(node)
        print(node, end=" ")

        for neighbour in graph[node]:
            dfs(graph, neighbour, visited)

visited = set()
dfs(graph, 'A', visited)
