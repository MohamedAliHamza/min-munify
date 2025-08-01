from collections import deque

from apps.nodes.models import Node, Edge


def find_path(from_node: str, to_node: str) -> list[str] | None:
    if from_node == to_node:
        return [from_node]

    try:
        start = Node.objects.get(name=from_node)
        goal = Node.objects.get(name=to_node)
    except Node.DoesNotExist:
        return None

    visited = set()
    queue = deque([(start, [start.name])])

    while queue:
        current_node, path = queue.popleft()
        visited.add(current_node.id)

        edges = Edge.objects.filter(from_node=current_node)
        for edge in edges:
            neighbor = edge.to_node
            if neighbor.id in visited:
                continue
            if neighbor == goal:
                return path + [neighbor.name]
            queue.append((neighbor, path + [neighbor.name]))

    return None
