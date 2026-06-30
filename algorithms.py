import heapq
from collections import deque

def dijkstra(graph, src, dst):
    pq=[(0,src,[])]
    seen={}
    while pq:
        d,u,path=heapq.heappop(pq)
        if u in seen: continue
        seen[u]=d
        path=path+[u]
        if u==dst:
            return d,path
        for v,w in graph.neighbors(u):
            if v not in seen:
                heapq.heappush(pq,(d+w,v,path))
    return float("inf"),[]

def bfs(graph,src,dst):
    q=deque([(src,[src])]); seen={src}
    while q:
        u,path=q.popleft()
        if u==dst:
            dist=0
            for i in range(len(path)-1):
                for v,w in graph.neighbors(path[i]):
                    if v==path[i+1]:
                        dist+=w; break
            return dist,path
        for v,_ in graph.neighbors(u):
            if v not in seen:
                seen.add(v)
                q.append((v,path+[v]))
    return float("inf"),[]
