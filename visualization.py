import networkx as nx
import matplotlib.pyplot as plt

def draw(graph,path=None):
    G=nx.Graph()
    for u in graph.nodes():
        for v,w in graph.neighbors(u):
            G.add_edge(u,v,weight=w)
    pos=nx.spring_layout(G,seed=42)
    nx.draw(G,pos,with_labels=True)
    nx.draw_networkx_edge_labels(G,pos,edge_labels=nx.get_edge_attributes(G,'weight'))
    if path and len(path)>1:
        edges=list(zip(path,path[1:]))
        nx.draw_networkx_edges(G,pos,edgelist=edges,width=3)
    plt.show()
