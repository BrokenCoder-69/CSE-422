###############################
#                             #
#                             #
#          Task-1             #
#                             #    
#                             #
###############################



import random
import math

width = 25
height = 25
mutation_rate = random.uniform(0.05, 0.10)  # Random mutation rate between 5% and 10%


components = {
    'ALU': (5, 5),
    'Cache': (7, 4),
    'CU': (4, 4),
    'RF': (6, 6),
    'Dec': (5, 3),
    'FPU': (5, 5)
}
component_name = list(components)



connections = [
    ('RF', 'ALU'),
    ('CU', 'ALU'),
    ('ALU', 'Cache'),
    ('RF', 'FPU'),
    ('Cache', 'Dec'),
    ('Dec', 'FPU')
]

#Calculating Center Position
def center(position, name):
    w, h = components[name]
    return position[0] + w / 2, position[1] + h / 2           #Adding half of w,h gives the center position

#Calculating Overlap 
def is_overlap(position1, name1, position2, name2):
    x1, y1 = position1
    w1, h1 = components[name1]
    x2, y2 = position2
    w2, h2 = components[name2]
    return not (x1 + w1 <= x2 
                or x2 + w2 <= x1 
                or y1 + h1 <= y2
                or y2 + h2 <= y1)






#Fitness Function
def fitness_function(layout):

    #Overlapping checking (Should be 0)
    overlap = 0
    for i in range(6):
        for j in range(i+1, 6):
            if is_overlap(layout[i], component_name[i], layout[j], component_name[j]):
                overlap += 1    #overlap hoile 1 baray dibo then oi onujayi kaj korbo

    #Wiring Distance 
    wiring_length = 0
    for a, b in connections:
        i = component_name.index(a)
        j = component_name.index(b)
        x1, y1 = center(layout[i], a)           #Calculating center position as they are connected to center
        x2, y2 = center(layout[j], b)           #layout[i] and layout[j] are the coordinates of the components (bottom left)
        wiring_length += math.sqrt((x1 - x2)**2 + (y1 - y2)**2)      #Calculating distance between the two components


    all_x_coordinates = []          #list of all left and right x-coordinates of all components.
    all_y_coordinates = []          #list of all up and down y-coordinates of all components.
    for i in range(6):
        x, y = layout[i]        #Contains bottom left values
        w, h = components[component_name[i]]
        all_x_coordinates += [x, x + w]        #x + w the right edge
        all_y_coordinates += [y, y + h]        #y + h: the top edge
    bounding_area = (max(all_x_coordinates) - min(all_x_coordinates)) * (max(all_y_coordinates) - min(all_y_coordinates)) 

    # Heavily penalize overlap
    alpha = 1000
    beta = 2
    gamma = 1

    score = -(alpha * overlap + beta * wiring_length + gamma * bounding_area)
    return score, wiring_length, bounding_area, overlap







#Chromosome Representation / Encoding: Choosing random between width and height
def random_layout():
    layout = []         #Keeping the coordianates here
    for name in component_name:
        w, h = components[name]          #Extract the width and height of the component
        x = random.randint(0, width - w)    #Randomly choose x  and y coordinate
        y = random.randint(0, height - h)    
        layout.append((x, y))       #Storing the coordinates in the layout

        # print (layout)            Each time it will give different layout
    return layout








#Mutation Function
def mutate(layout):
    if random.random() < mutation_rate:          #Perform mutation based on probability
        idx = random.randint(0, 5)          #Randomly choosing a component to mutate
        w, h = components[component_name[idx]]            #Get the width and height of that component
        x = random.randint(0, width - w)
        y = random.randint(0, height - h)
        layout[idx] = (x, y)                #Storing new coordinates in the layout
    return layout



#Crossover Function
def crossover(parent1, parent2):
  cutting_points = random.randint(1, 5)
  child1 = parent1[:cutting_points] + parent2[cutting_points:]
  child2 = parent2[:cutting_points] + parent1[cutting_points:]
  return child1, child2





#Here comes the Big Show the one and only Genetic Algorithm
choromoso_count = 6                #Number of Chromosomes
iteration = 15                   #Iterations

chromosomes = [random_layout() for i in range(choromoso_count)]        #Actual Chromosomes
best_coordinates = None
best_score = float('-inf')          

for i in range(iteration):
    fit_scores = [fitness_function(fitness) for fitness in chromosomes]                              #Returns score, wiring_length, bounding_area, overlap


    sorted_scores = sorted(range(choromoso_count), key=lambda i: fit_scores[i][0], reverse=True)          #Score dhore sort kortesi

    if fit_scores[sorted_scores[0]][0] > best_score:               #As already sorted, so 0,0 index has the best value
        best_score = fit_scores[sorted_scores[0]][0]
        best_coordinates = chromosomes[sorted_scores[0]]

    next_iteration = [chromosomes[sorted_scores[0]], 
                      chromosomes[sorted_scores[1]]]  #Keeping the best 2 values, dutir beshi r noy ekti hole bhalo hoy :(


    while len(next_iteration) < choromoso_count:
        parent1 = random.choice(chromosomes)                     #Parent 1
        parent2 = random.choice(chromosomes)                     #Parent 2
        child1, child2 = crossover(parent1, parent2)                  #Child 1 and Child 2
        next_iteration.append(mutate(child1))
        if len(next_iteration) < choromoso_count:
            next_iteration.append(mutate(child2))

    chromosomes = next_iteration              #Starting again





final_score, wiring_length, bounding_area, overlaps = fitness_function(best_coordinates)
print("Best Layout Strategy:")
print("Chromosome (raw coordinates):", best_coordinates)
print()

for i in range(6):
    print(f"{component_name[i]}: Bottom-left at {best_coordinates[i]}")

print("\nTotal Fitness Value:", round(final_score, 2))
print("Total Wiring Distance:", round(wiring_length, 2))
print("Bounding Box Area:", bounding_area)
print("Total Overlap Count:", overlaps)










###############################
#                             #
#                             #
#          Task-2             #
#                             #    
#                             #
###############################
import random
import math

width = 25
height = 25
mutation_rate = random.uniform(0.05, 0.10)  # Random mutation rate between 5% and 10%


components = {
    'ALU': (5, 5),
    'Cache': (7, 4),
    'CU': (4, 4),
    'RF': (6, 6),
    'Dec': (5, 3),
    'FPU': (5, 5)
}
component_name = list(components)



connections = [
    ('RF', 'ALU'),
    ('CU', 'ALU'),
    ('ALU', 'Cache'),
    ('RF', 'FPU'),
    ('Cache', 'Dec'),
    ('Dec', 'FPU')
]

#Calculating Center Position
def center(position, name):
    w, h = components[name]
    return position[0] + w / 2, position[1] + h / 2           #Adding half of w,h gives the center position

#Calculating Overlap 
def is_overlap(position1, name1, position2, name2):
    x1, y1 = position1
    w1, h1 = components[name1]
    x2, y2 = position2
    w2, h2 = components[name2]
    return not (x1 + w1 <= x2 
                or x2 + w2 <= x1 
                or y1 + h1 <= y2
                or y2 + h2 <= y1)






#Fitness Function
def fitness_function(layout):

    #Overlapping checking (Should be 0)
    overlap = 0
    for i in range(6):
        for j in range(i+1, 6):
            if is_overlap(layout[i], component_name[i], layout[j], component_name[j]):
                overlap += 1    #overlap hoile 1 baray dibo then oi onujayi kaj korbo

    #Wiring Distance 
    wiring_length = 0
    for a, b in connections:
        i = component_name.index(a)
        j = component_name.index(b)
        x1, y1 = center(layout[i], a)           #Calculating center position as they are connected to center
        x2, y2 = center(layout[j], b)           #layout[i] and layout[j] are the coordinates of the components (bottom left)
        wiring_length += math.sqrt((x1 - x2)**2 + (y1 - y2)**2)      #Calculating distance between the two components


    all_x_coordinates = []          #list of all left and right x-coordinates of all components.
    all_y_coordinates = []          #list of all up and down y-coordinates of all components.
    for i in range(6):
        x, y = layout[i]        #Contains bottom left values
        w, h = components[component_name[i]]
        all_x_coordinates += [x, x + w]        #x + w the right edge
        all_y_coordinates += [y, y + h]        #y + h: the top edge
    bounding_area = (max(all_x_coordinates) - min(all_x_coordinates)) * (max(all_y_coordinates) - min(all_y_coordinates)) 

    # Heavily penalize overlap
    alpha = 1000
    beta = 2
    gamma = 1

    score = -(alpha * overlap + beta * wiring_length + gamma * bounding_area)
    return score, wiring_length, bounding_area, overlap







#Chromosome Representation / Encoding: Choosing random between width and height
def random_layout():
    layout = []         #Keeping the coordianates here
    for name in component_name:
        w, h = components[name]          #Extract the width and height of the component
        x = random.randint(0, width - w)    #Randomly choose x  and y coordinate
        y = random.randint(0, height - h)    
        layout.append((x, y))       #Storing the coordinates in the layout

        # print (layout)            Each time it will give different layout
    return layout








#Mutation Function
def mutate(layout):
    if random.random() < mutation_rate:          #Perform mutation based on probability
        idx = random.randint(0, 5)          #Randomly choosing a component to mutate
        w, h = components[component_name[idx]]            #Get the width and height of that component
        x = random.randint(0, width - w)
        y = random.randint(0, height - h)
        layout[idx] = (x, y)                #Storing new coordinates in the layout
    return layout



# Two-Point Crossover Function
def crossover(parent1, parent2):
    i = random.randint(0, 4)         #1
    j = random.randint(i + 1, 5)     #2

    #2 point crossover
    child1 = parent1[:i] + parent2[i:j] + parent1[j:]
    child2 = parent2[:i] + parent1[i:j] + parent2[j:]
    return child1, child2





#Here comes the Big Show the one and only Genetic Algorithm

choromoso_count = 6                #Number of Chromosomes
iteration = 15                   #Iterations

chromosomes = [random_layout() for i in range(choromoso_count)]        #Actual Chromosomes
best_coordinates = None
best_score = float('-inf')          

for i in range(iteration):
    fit_scores = [fitness_function(fitness) for fitness in chromosomes]                              #Returns score, wiring_length, bounding_area, overlap


    sorted_scores = sorted(range(choromoso_count), key=lambda i: fit_scores[i][0], reverse=True)          #Score dhore sort kortesi

    if fit_scores[sorted_scores[0]][0] > best_score:               #As already sorted, so 0,0 index has the best value
        best_score = fit_scores[sorted_scores[0]][0]
        best_coordinates = chromosomes[sorted_scores[0]]

    next_iteration = [chromosomes[sorted_scores[0]], 
                      chromosomes[sorted_scores[1]]] #Keeping the best 2 values, dutir beshi r noy ekti hole bhalo hoy :(

    while len(next_iteration) < choromoso_count:
        parent1 = random.choice(chromosomes)                     #Parent 1
        parent2 = random.choice(chromosomes)                     #Parent 2
        child1, child2 = crossover(parent1, parent2)                  #Child 1 and Child 2
        next_iteration.append(mutate(child1))
        if len(next_iteration) < choromoso_count:
            next_iteration.append(mutate(child2))

    chromosomes = next_iteration              #Starting again





final_score, wiring_length, bounding_area, overlaps = fitness_function(best_coordinates)
print("Best Layout Strategy:")
print("Chromosome (raw coordinates):", best_coordinates)
print()

for i in range(6):
    print(f"{component_name[i]}: Bottom-left at {best_coordinates[i]}")

print("\nTotal Fitness Value:", round(final_score, 2))
print("Total Wiring Distance:", round(wiring_length, 2))
print("Bounding Box Area:", bounding_area)
print("Total Overlap Count:", overlaps)
