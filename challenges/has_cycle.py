def has_cycle(graph: dict[str, list[str]]) -> bool:
    anteriores = set()
    proximos = set()

    def dfs(node):
        if node in proximos:
            return True
        if node in anteriores:
            return False
        proximos.add(node)
        for vizinho in graph[node]:
            if dfs(vizinho):
                return True
        proximos.remove(node)
        anteriores.add(node)
        return False
    for node in graph:
        if dfs(node):
            return True

    return False
