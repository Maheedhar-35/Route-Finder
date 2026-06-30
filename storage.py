import json
from graph import Graph

def save(graph,file):
    data={u:graph.neighbors(u) for u in graph.nodes()}
    with open(file,"w") as f:
        json.dump(data,f)

def load(file):
    with open(file) as f:
        data=json.load(f)
    g=Graph()
    done=set()
    for u,adj in data.items():
        g.add_location(u)
        for v,w in adj:
            if (v,u) not in done:
                g.add_road(u,v,w)
                done.add((u,v))
    return g
