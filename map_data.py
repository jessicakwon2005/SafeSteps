
# Coordinates of each location in miles
locations = {
    "Library": (0, 0),
    "Main Walk": (0.2, 0.3),
    "Alley": (0.2, 0),
    "Side Street": (0.2, -0.2),
    "Apartment": (0.4, 0)
}

# Each path contains a destination, distance, and safety score
graph = {
    "Library": [
        ("Main Walk", 0.4, 8),
        ("Alley", 0.25, 1),
        ("Side Street", 0.3, 5)
    ],

    "Main Walk": [
        ("Library", 0.4, 8),
        ("Apartment", 0.4, 8)
    ],

    "Alley": [
        ("Library", 0.25, 1),
        ("Apartment", 0.25, 1)
    ],

    "Side Street": [
        ("Library", 0.3, 5),
        ("Apartment", 0.3, 5)
    ],

    "Apartment": [
        ("Main Walk", 0.4, 8),
        ("Alley", 0.25, 1),
        ("Side Street", 0.3, 5)
    ]
}
