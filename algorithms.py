"""BFS and Dijkstra written from scratch (no pathfinding libraries)."""
from collections import deque


def _rebuild(parent, goal):
    """Follow parent links back from the goal, then reverse."""
    path = []
    while goal is not None:
        path.append(goal)
        goal = parent[goal]
    return path[::-1]


def bfs(graph, start, goal):
    """Route with the fewest roads, or None if unreachable."""
    queue = deque([start])
    parent = {start: None}          # also serves as the visited set
    while queue:
        current = queue.popleft()
        if current == goal:
            return _rebuild(parent, goal)
        for neighbor in graph[current]:
            if neighbor not in parent:
                parent[neighbor] = current
                queue.append(neighbor)
    return None


def dijkstra(graph, start, goal):
    """Route with the smallest total distance, or None if unreachable."""
    distance = {start: 0}
    parent = {start: None}
    unvisited = set(graph)
    while unvisited:
        reachable = [p for p in unvisited if p in distance]
        if not reachable:
            break
        current = min(reachable, key=distance.get)
        if current == goal:
            return _rebuild(parent, goal)
        unvisited.remove(current)
        for neighbor, km in graph[current].items():
            new_distance = distance[current] + km
            if neighbor not in distance or new_distance < distance[neighbor]:
                distance[neighbor] = new_distance
                parent[neighbor] = current
    return None


def route_length(graph, path):
    return sum(graph[a][b] for a, b in zip(path, path[1:]))
