
import heapq
import math
from map_data import graph, locations


# Estimate the remaining distance
def heuristic(current, goal):
    x1, y1 = locations[current]
    x2, y2 = locations[goal]

    return math.sqrt((x2 - x1)**2 + (y2 - y1)**2)


# Calculate the cost of a walking path
def calculate_cost(distance, safety, safety_weight):
    return distance + safety_weight * (10 - safety)


# A* Search algorithm
def astar(start, goal, safety_weight=0.1):

    frontier = []

    heapq.heappush(frontier, (heuristic(start, goal), 0, start, [start]))

    best_cost = {start: 0}

    while frontier:

        f, g, current, path = heapq.heappop(frontier)

        if g > best_cost[current]:
            continue

        # Check if we reached the destination
        if current == goal:
            return path, g

        # Explore neighboring locations
        for neighbor, distance, safety in graph[current]:

            cost = calculate_cost(distance, safety, safety_weight)

            new_g = g + cost

            if neighbor not in best_cost or new_g < best_cost[neighbor]:

                best_cost[neighbor] = new_g

                h = heuristic(neighbor, goal)

                new_f = new_g + h

                new_path = path + [neighbor]

                heapq.heappush(frontier, (new_f, new_g, neighbor, new_path))

    return None, float("inf")
