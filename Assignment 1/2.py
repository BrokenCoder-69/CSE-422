def load(filename):
    with open(filename, 'r') as inputs:
        lines = [bortoman.strip() for bortoman in inputs if bortoman.strip()]  # Remove blank lines

    n, m = map(int, lines[0].split())       #Nodes/Vertex & Edges
    start, goal = map(int, lines[1].split())        #STart & Goal


    #Taking the Heuristic Values
    heuristics_lines = lines[2 : 2+n]
    heuristics_values = {}          #key=node and val=hval
    for i in heuristics_lines:
        node, h = map(int, i.split())
        heuristics_values[node] = h
    # print(heuristics_values)

    #Taking the Edges
    edges_lines = lines[2 + n:]
    edges_list = []
    for line in edges_lines:
        node_1, node_2 = map(int, line.split())
        edges_list.append((node_1, node_2))
    # print(edges_list)
    return n, m, start, goal, heuristics_values, edges_list


def is_admissible(filename):
    n, m, start, goal, heuristics, edges = load(filename)

    routes = {}              #Node Number : Connected Nodes
    for node in range(1, n + 1):
        routes[node] = []
    for edge in edges:
        node_1 = edge[0]
        node_2 = edge[1]

        routes[node_1].append(node_2)  # Add node_1 to node_2 neighbor list
        routes[node_2].append(node_1)  # Add node_2 to node_1 neighbor list









    # BFS to find shortest distances from goal to close
    def bfs(goal_node):


        distance = {}
        for i in range(1, n + 1):   
            distance[i] = float('inf')          # Sets the initial distance to every node as infinity


        distance[goal_node] = 0         #Distance from the goal node 
        queue = [goal_node]
        while queue:
            node = queue.pop(0)
            # Explore all neighboring nodes of the current node
            for neighbor in routes[node]:
                if distance[neighbor] > distance[node] + 1:         #new path to the neighbor > current known path
                    distance[neighbor] = distance[node] + 1         #Update the shortest distance
                    queue.append(neighbor)
        return distance

    actual_distance = bfs(goal)

    # Check Admissibility
    inadmissible_nodes = []
    for node in range(1, n + 1):
        if heuristics[node] > actual_distance[node]:
            inadmissible_nodes.append(node)



    if not inadmissible_nodes:
        print("1, The heuristic values are Admissible.")
    else:
        print("0, The heuristic values are *not* admissible.")
        print("Inadmissible nodes:", *inadmissible_nodes)


is_admissible("input2.txt")
