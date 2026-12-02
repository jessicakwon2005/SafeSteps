# SafeSteps - AI Safety Priority Navigation

Jessica Kwon  
CMSC 471 - Homework 4 Optional Prototype

## Project Overview

SafeSteps is an AI navigation system that uses A* Search to recommend walking routes based on distance and safety. The program uses a simulated UMBC campus map and allows users to compare the shortest route with a safety-prioritized route.

## AI Implementation

The campus is represented as a weighted graph where locations are nodes and walking paths are edges. Each path has a distance and a safety score from 0 to 10.

The cost function is:

Cost = Distance + Safety Weight * (10 - Safety Score)

The heuristic uses 0.8 times the Euclidean distance to the destination.

Users can adjust the safety weight from 0 to 0.3. Increasing the weight makes the algorithm prioritize paths with higher safety scores.

## Features

- Starting location and destination selection.
- Adjustable safety weight.
- Visual campus map with highlighted routes.
- Lavender shortest route and pink safety-prioritized route.
- Comparison of distance, average safety score, and combined cost.

## Project Files

- main.py: Graphical user interface.
- astar.py: A* Search and route calculations.
- map_data.py: Simulated campus map and safety scores.

## How to Run

Python 3 and Tkinter are required. No additional libraries need to be installed.

Run the following command in the project directory:

```bash
python main.py
```

## Demonstration

Select ITE as the starting location and Residence Halls as the destination. Click Find Routes and adjust the safety weight to observe how the recommended route changes.

## Limitations and Future Improvements

The distances and safety scores are simulated and do not represent actual campus conditions. This prototype is not intended for real-world navigation. Future improvements could include real campus map data, recent police reports, street lighting, sidewalk availability, and pedestrian traffic.