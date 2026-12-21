"""Detect cycles in the required lesson graph."""


def cycles(edges: dict[str, list[str]]) -> list[list[str]]:
    visited = set()
    active = []
    positions = {}
    found = []

    def walk(node: str) -> None:
        if node in positions:
            found.append([*active[positions[node] :], node])
            return
        if node in visited or node not in edges:
            return
        positions[node] = len(active)
        active.append(node)
        for dependency in edges[node]:
            walk(dependency)
        active.pop()
        del positions[node]
        visited.add(node)

    for node in edges:
        walk(node)
    return found
