from collections import defaultdict

class Graph:
    def __init__(self):
        self.adj = defaultdict(list)

    def add_location(self, name):
        self.adj[name]

    def add_road(self, u, v, w):
        self.adj[u].append((v, w))
        self.adj[v].append((u, w))

    def neighbors(self, u):
        return self.adj[u]

    def nodes(self):
        return list(self.adj.keys())
