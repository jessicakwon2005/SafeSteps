
import tkinter as tk
from tkinter import ttk
from map_data import locations, paths
from astar import astar, route_stats


# Create the main window
root = tk.Tk()
root.title("UMBC Safety Priority Navigation")
root.geometry("850x800")
root.configure(bg="#f5f5f5")


# Title
tk.Label(
    root,
    text="UMBC Safety Priority Navigation",
    font=("Arial", 22, "bold"),
    bg="#f5f5f5"
).pack(pady=10)

tk.Label(
    root,
    text="A* Search Walking Route Comparison",
    font=("Arial", 12),
    bg="#f5f5f5"
).pack()


# Starting location and destination
controls = tk.Frame(root, bg="#f5f5f5")
controls.pack(pady=15)

start_var = tk.StringVar(value="ITE")
goal_var = tk.StringVar(value="Residence Halls")

tk.Label(controls, text="Starting Location:").grid(
    row=0, column=0, padx=10
)

ttk.Combobox(
    controls,
    textvariable=start_var,
    values=list(locations.keys()),
    state="readonly",
    width=20
).grid(row=1, column=0, padx=10)

tk.Label(controls, text="Destination:").grid(
    row=0, column=1, padx=10
)

ttk.Combobox(
    controls,
    textvariable=goal_var,
    values=list(locations.keys()),
    state="readonly",
    width=20
).grid(row=1, column=1, padx=10)


# Safety weight slider
safety_weight = tk.DoubleVar(value=0.1)

tk.Scale(
    root,
    from_=0,
    to=0.3,
    resolution=0.01,
    orient="horizontal",
    variable=safety_weight,
    label="Safety Weight",
    length=350,
    bg="#f5f5f5"
).pack()


# Map canvas
canvas = tk.Canvas(
    root,
    width=650,
    height=340,
    bg="white"
)
canvas.pack(pady=10)


# Convert map coordinates into screen coordinates
def screen_position(location):

    x, y = locations[location]

    return 125 + x * 1000, 290 - y * 600


# Draw a route on the map
def draw_route(path, color, width, dash=None):

    if not path:
        return

    for i in range(len(path) - 1):

        x1, y1 = screen_position(path[i])
        x2, y2 = screen_position(path[i + 1])

        canvas.create_line(
            x1, y1, x2, y2,
            fill=color,
            width=width,
            dash=dash
        )


# Draw the campus map
def draw_map(shortest=None, recommended=None):

    canvas.delete("all")

    # Draw all available walking paths
    for start, end, distance, safety in paths:

        x1, y1 = screen_position(start)
        x2, y2 = screen_position(end)

        canvas.create_line(
            x1, y1, x2, y2,
            fill="gray",
            width=2
        )

    # Highlight the recommended route
    draw_route(recommended, "green", 7)

    # Highlight the shortest route
    draw_route(shortest, "orange", 3, (6, 4))

    # Draw campus locations
    for location in locations:

        x, y = screen_position(location)

        canvas.create_oval(
            x - 8, y - 8,
            x + 8, y + 8,
            fill="#333333"
        )

        canvas.create_text(
            x, y - 18,
            text=location,
            font=("Arial", 10, "bold")
        )


# Route results
results = tk.Label(
    root,
    text="Select locations and click Find Routes.",
    font=("Arial", 11),
    bg="#f5f5f5",
    justify="left",
    wraplength=800
)


# Find and compare both routes
def find_routes():

    start = start_var.get()
    goal = goal_var.get()
    weight = safety_weight.get()

    if start == goal:
        results.config(
            text="Please select two different locations."
        )
        draw_map()
        return

    # Find the shortest route
    shortest, shortest_cost = astar(start, goal, 0)

    # Find the safety-prioritized route
    recommended, recommended_cost = astar(
        start, goal, weight
    )

    if not shortest or not recommended:
        results.config(text="No available route.")
        draw_map()
        return

    # Compare both routes using the same safety weight
    short_stats = route_stats(shortest, weight)
    safe_stats = route_stats(recommended, weight)

    draw_map(shortest, recommended)

    results.config(
        text=(
            "SHORTEST ROUTE\n"
            + " -> ".join(shortest)
            + f"\nDistance: {short_stats['distance']} miles"
            + f" | Safety: {short_stats['safety']}/10"
            + f" | Combined Cost: {short_stats['cost']}"
            + "\n\nSAFETY-PRIORITIZED ROUTE\n"
            + " -> ".join(recommended)
            + f"\nDistance: {safe_stats['distance']} miles"
            + f" | Safety: {safe_stats['safety']}/10"
            + f" | Combined Cost: {safe_stats['cost']}"
        )
    )


# Find Routes button
tk.Button(
    root,
    text="Find Routes",
    command=find_routes,
    bg="#ffcc33",
    font=("Arial", 12, "bold"),
    width=20
).pack(pady=5)


# Map legend
legend = tk.Frame(root, bg="#f5f5f5")
legend.pack(pady=5)

tk.Label(
    legend,
    text="--- Shortest Route",
    fg="darkorange",
    bg="#f5f5f5"
).pack(side="left", padx=10)

tk.Label(
    legend,
    text="--- Safety-Prioritized Route",
    fg="green",
    bg="#f5f5f5"
).pack(side="left", padx=10)

results.pack(pady=10)

tk.Label(
    root,
    text="Simulated campus data. Not intended for real navigation.",
    font=("Arial", 9),
    fg="gray",
    bg="#f5f5f5"
).pack(pady=5)


# Display the initial map
draw_map()

# Keep the window running
root.mainloop()
