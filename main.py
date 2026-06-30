from graph import Graph
from algorithms import dijkstra,bfs
from visualization import draw
from storage import save,load
import os

g=Graph()


while True:
    print("\n1.Add Location")
    print("2.Add Road")
    print("3.Dijkstra")
    print("4.BFS")
    print("5.Visualize")
    print("6.Save") 
    print("7.Load")
    print("8.Clear Graph")
    print("9.Exit")
    ch=input("Choice: ")
    if ch=="1":
        g.add_location(input("Location: "))
    elif ch=="2":
        u=input("From: ");v=input("To: ");w=int(input("Distance: "))
        g.add_road(u,v,w)
    elif ch=="3":
        s=input("Source: ");t=input("Destination: ")
        d,p=dijkstra(g,s,t)
        print("Distance:",d,"\nPath:"," -> ".join(p))
    elif ch=="4":
        s=input("Source: ");t=input("Destination: ")
        d,p=bfs(g,s,t)
        print("Distance:",d,"\nPath:"," -> ".join(p))
    elif ch=="5":
        s=input("Source: ");t=input("Destination: ")
        _,p=dijkstra(g,s,t)
        draw(g,p)
    elif ch=="6":
        save(g,"map_data.json")
        print("Saved.")
    elif ch=="7":
        if os.path.exists("map_data.json"):
            g=load("map_data.json")
            print("Loaded.")
    elif ch == "8":
        confirm = input("Are you sure you want to clear the graph? (y/n): ")

        if confirm.lower() == "y":
            g = Graph()
            print("Graph cleared successfully!")
        else:
            print("Operation cancelled.")

    elif ch == "9":
        break