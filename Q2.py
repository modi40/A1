graph = {
    1: [2, 3],
    2: [4, 5],
    3: [6, 7],
    4: [8],
    5: [8],
    6: [8],
    7: [8],
    8: []
}

visited = set()

def dfs(node, goal):
    if node not in visited:
        print(node, end=" ")
        visited.add(node)
        if node == goal:
            return True
        for neighbour in graph[node]:
            if dfs(neighbour, goal):
                return True
    return False

start = int(input("Enter initial node: "))
goal = int(input("Enter goal node: "))
print("DFS Traversal:")
if not dfs(start, goal):
    print("\nGoal node not found")
