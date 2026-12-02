
# Coordinates of campus locations in miles
locations = {
    "Library": (0.2, 0.4),
    "Commons": (0, 0.3),
    "ITE": (0.4, 0.3),
    "Academic Row": (0.2, 0.2),
    "UC": (0, 0.1),
    "True Grit's": (0.4, 0.1),
    "Residence Halls": (0.2, 0)
}

# Each path contains:
# starting location, destination, distance, safety score
paths = [
    ("Library", "Commons", 0.25, 9),
    ("Library", "ITE", 0.25, 5),
    ("Commons", "Academic Row", 0.2, 8),
    ("ITE", "Academic Row", 0.2, 3),
    ("Commons", "UC", 0.25, 9),
    ("ITE", "True Grit's", 0.25, 2),
    ("Academic Row", "UC", 0.2, 8),
    ("Academic Row", "True Grit's", 0.2, 6),
    ("UC", "Residence Halls", 0.25, 9),
    ("True Grit's", "Residence Halls", 0.25, 5),
    ("UC", "True Grit's", 0.4, 6)
]

# Create an empty graph
graph = {}

for location in locations:
    graph[location] = []

# Add paths in both directions
for start, end, distance, safety in paths:
    graph[start].append((end, distance, safety))
    graph[end].append((start, distance, safety))
