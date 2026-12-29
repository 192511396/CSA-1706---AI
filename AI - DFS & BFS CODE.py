from collections import deque

graph = {
    0: [1],
    1: [2, 3],
    2: [],
    3: [4, 8],
    4: [5, 6],
    5: [7],
    6: [],
    7: [],
    8: []
}


def bfs(start):
    visited = set()
    queue = deque([start])

    while queue:
        node = queue.popleft()

        if node not in visited:
            print(node, end=" ")
            visited.add(node)

            for neighbor in graph[node]:
                if neighbor not in visited:
                    queue.append(neighbor)


def dfs(node, visited):
    if node not in visited:
        print(node, end=" ")
        visited.add(node)

        for neighbor in graph[node]:
            dfs(neighbor, visited)

print("BFS Traversal 1:")
bfs(0)

print("\nDFS Traversal 2:")
dfs(0, set())
print()
from collections import deque

graph = {
    0: [1],
    1: [2, 3],
    2: [],
    3: [4, 8],
    4: [5, 6],
    5: [7],
    6: [],
    7: [],
    8: []
}

def bfs(start):
    visited = set()
    queue = deque([start])

    while queue:
        node = queue.popleft()

        if node not in visited:
            print(node, end=" ")
            visited.add(node)

            for neighbor in graph[node]:
                if neighbor not in visited:
                    queue.append(neighbor)

# DFS - Depth First Search
def dfs(node, visited):
    if node not in visited:
        print(node, end=" ")
        visited.add(node)

        for neighbor in graph[node]:
            dfs(neighbor, visited)

print("BFS Traversal 3:")
bfs(0)

print("\nDFS Traversal 4:")
dfs(0, set())
print()

from collections import deque

graph = {
    1: [2, 3],
    2: [4, 5],
    3: [],
    4: [5],
    5: []
}


def bfs(start):
    visited = set()
    queue = deque([start])

    while queue:
        node = queue.popleft()

        if node not in visited:
            print(node, end=" ")
            visited.add(node)

            for neighbor in graph[node]:
                if neighbor not in visited:
                    queue.append(neighbor)


def dfs(node, visited):
    if node not in visited:
        print(node, end=" ")
        visited.add(node)

        for neighbor in graph[node]:
            dfs(neighbor, visited)

print("BFS Traversal 5:")
bfs(1)

print("\nDFS Traversal 6:")
dfs(1, set())
print()

from collections import deque

graph = {
    0: [1],
    1: [2, 3],
    2: [],
    3: [4, 8],
    4: [5, 6],
    5: [7],
    6: [],
    7: [],
    8: []
}


def bfs(start):
    visited = set()
    queue = deque([start])

    while queue:
        node = queue.popleft()

        if node not in visited:
            print(node, end=" ")
            visited.add(node)

            for neighbor in graph[node]:
                if neighbor not in visited:
                    queue.append(neighbor)


def dfs(node, visited):
    if node not in visited:
        print(node, end=" ")
        visited.add(node)

        for neighbor in graph[node]:
            dfs(neighbor, visited)

print("BFS Traversal: 7")
bfs(0)

print("\nDFS Traversal: 8")
dfs(0, set())
print()

from collections import deque

graph = {
    1: [2, 3],
    2: [5, 6],
    3: [4, 7],
    4: [8],
    5: [],
    6: [],
    7: [],
    8: [7]
}


def bfs(start):
    visited = set()
    queue = deque([start])

    while queue:
        node = queue.popleft()

        if node not in visited:
            print(node, end=" ")
            visited.add(node)

            for neighbor in graph[node]:
                if neighbor not in visited:
                    queue.append(neighbor)


def dfs(node, visited):
    if node not in visited:
        print(node, end=" ")
        visited.add(node)

        for neighbor in graph[node]:
            dfs(neighbor, visited)

print("BFS Traversal - 9:")
bfs(1)

print("\nDFS Traversal - 10:")
dfs(1, set())
print()


