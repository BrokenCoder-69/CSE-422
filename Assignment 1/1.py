#Opening and Reading the file
def load(filename):
    with open(filename, 'r') as inputs:
        lines = [bortoman.strip() for bortoman in inputs if bortoman.strip()]     #removing spaces

    m, n = map(int, lines[0].split(','))    #for this code 5 col 6 row
    maze_area = lines[1:-2]
    maze_limit = [bortoman.split() for bortoman in maze_area]       #making a separated list for each - line by line
    # print(maze_limit)

    start = eval(lines[-2].split(':')[1].strip())   #conversion -> tuple
    end = eval(lines[-1].split(':')[1].strip())

    return n, m, start, end, maze_limit


#Calculating the Heuristic Value
def heuristic(x1, y1, x2, y2):
    return abs(x1 - x2) + abs(y1 - y2)

#Setting up the movement
def movement():
    # Moving R and D first
    return [(0, 1, 'R'), (1, 0, 'D'), (0, -1, 'L'), (-1, 0, 'U')]

#Starting khoj the search
def astarSearch(n, m, start, end, maze_limit):  #height, width, start, end, mazelist
    startx, starty = start  
    endx, endy = end


    priorq = [(heuristic(startx, starty, endx, endy), 0, startx, starty, '')]           #heuristic (f), cost till (g), x, y, paths till
    # print(priorq)
    # visited = dict()  # Tracking down best costs to each cell (g)



    while priorq:
        # Find node with minimum f
        min_index = 0
        for i in range(1, len(priorq)):         #comparing with the rest
            if priorq[i][0] < priorq[min_index][0]:                 # f < min by index
                min_index = i

        f, g, x, y, nodes = priorq.pop(min_index)        #pop min index to show child

        if (x, y) == (endx, endy):          #goal
            sheii = {
                'U': 'Up',
                'D': 'Down',
                'L': 'Left',
                'R': 'Right'
            }
            result = ' → '.join(sheii[key] for key in nodes)
            print(result)
            print("Total Steps:", g)
            return
        
#to make it graph search
        # # Skip if visited with better cost
        # if (x, y) in visited and visited[(x, y)] <= g:
        #     continue 
        # visited[(x, y)] = g
        # # print(visited)

        for row, col, move in movement():
            next_row, next_col = x + row, y + col
            if 0 <= next_row < n and 0 <= next_col < m and maze_limit[next_row][next_col] == '0':               #Row niche, Col -->  validation, validation an is0
                new_g = g + 1
                new_f = new_g + heuristic(next_row, next_col, endx, endy)
                priorq.append((new_f, new_g, next_row, next_col, nodes + move))

                # print(priorq)     TANDOBBBBBBBBBBBBBBB



    #Rasta nai bhai bashay jan ga
    print("No path found.")


filename = "input1.txt"
n, m, start, end, maze_limit = load(filename)

astarSearch(n, m, start, end, maze_limit)
