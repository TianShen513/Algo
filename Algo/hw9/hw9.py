import sys
from collections import deque

class Edge:
    def __init__(self, to, rev, cap):
        self.to = to
        self.rev = rev
        self.cap = cap

def bfs(s, t, parent, graph):
    visited = [False] * len(graph)
    queue = deque([s])
    visited[s] = True
    while queue:
        u = queue.popleft()
        for idx, edge in enumerate(graph[u]):
            if not visited[edge.to] and edge.cap > 0:
                visited[edge.to] = True
                parent[edge.to] = (u, idx)
                if edge.to == t:
                    return True
                queue.append(edge.to)
    return False

def max_flow(n, graph):
    flow = 0
    while True:
        parent = [None] * (n + 1)
        if not bfs(1, n, parent, graph):
            break
        path_flow = float('inf')
        v = n
        while v != 1:
            u, idx = parent[v]
            edge = graph[u][idx]
            path_flow = min(path_flow, edge.cap)
            v = u
        v = n
        while v != 1:
            u, idx = parent[v]
            edge = graph[u][idx]
            edge.cap -= path_flow
            graph[edge.to][edge.rev].cap += path_flow
            v = u
        flow += path_flow
    return flow

def main():
    input = sys.stdin.read().split()
    ptr = 0
    T = int(input[ptr])
    ptr += 1
    for _ in range(T):
        n = int(input[ptr])
        m = int(input[ptr + 1])
        ptr += 2
        graph = [[] for _ in range(n + 1)]
        for __ in range(m):
            u = int(input[ptr])
            v = int(input[ptr + 1])
            cap = int(input[ptr + 2])
            ptr += 3
            rev_v = len(graph[v])
            graph[u].append(Edge(v, rev_v, cap))
            rev_u = len(graph[u]) - 1
            graph[v].append(Edge(u, rev_u, 0))
        print(max_flow(n, graph))

if __name__ == "__main__":
    main()