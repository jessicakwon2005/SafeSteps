
import tkinter as tk
from tkinter import ttk
from map_data import locations, paths
from astar import astar, route_stats


# Color palette
BG = "#FFF0F5"
WHITE = "#FFFAFD"
PINK = "#FCE0EC"
ROSE = "#D45D94"
BERRY = "#934363"
LAVENDER = "#F0E7FA"
PURPLE = "#9273BD"
BORDER = "#E8B5CB"
MUTED = "#A56B83"


# Main window
root = tk.Tk()
root.title("SafeSteps | AI Safety Priority Navigation")
root.geometry("850x800")
root.configure(bg=BG)


# Dropdown styling
style = ttk.Style()
style.theme_use("clam")

style.configure(
    "TCombobox",
    fieldbackground=WHITE,
    background=PINK,
    foreground=BERRY,
    arrowcolor=BERRY,
    bordercolor=BORDER,
    padding=7
)

style.map(
    "TCombobox",
    fieldbackground=[("readonly", WHITE)],
    foreground=[("readonly", BERRY)]
)


# Header
tk.Label(
    root,
    text="♡",
    font=("Segoe UI", 20),
    fg=ROSE,
    bg=BG
).pack(pady=(8, 0))

tk.Label(
    root,
    text="SafeSteps",
    font=("Georgia", 32, "bold"),
    fg=BERRY,
    bg=BG
).pack()

tk.Label(
    root,
    text="AI Safety Priority Navigation",
    font=("Segoe UI", 12),
    fg=MUTED,
    bg=BG
).pack(pady=(0, 12))


# Location selection
controls = tk.Frame(root, bg=BG)
controls.pack(pady=5)

start_var = tk.StringVar(value="ITE")
goal_var = tk.StringVar(value="Residence Halls")

tk.Label(
    controls,
    text="Starting Location",
    font=("Segoe UI", 11, "bold"),
    fg=BERRY,
    bg=BG
).grid(row=0, column=0, sticky="w", padx=12)

tk.Label(
    controls,
    text="Destination",
    font=("Segoe UI", 11, "bold"),
    fg=BERRY,
    bg=BG
).grid(row=0, column=1, sticky="w", padx=12)

ttk.Combobox(
    controls,
    textvariable=start_var,
    values=list(locations.keys()),
    state="readonly",
    font=("Segoe UI", 11),
    width=25
).grid(row=1, column=0, padx=12, pady=5)

ttk.Combobox(
    controls,
    textvariable=goal_var,
    values=list(locations.keys()),
    state="readonly",
    font=("Segoe UI", 11),
    width=25
).grid(row=1, column=1, padx=12, pady=5)


# Safety weight slider
safety_weight = tk.DoubleVar(value=0.1)

tk.Label(
    root,
    text="Safety Weight",
    font=("Segoe UI", 11, "bold"),
    fg=BERRY,
    bg=BG
).pack(pady=(8, 0))

tk.Scale(
    root,
    from_=0,
    to=0.3,
    resolution=0.01,
    orient="horizontal",
    variable=safety_weight,
    length=450,
    bg=BG,
    fg=BERRY,
    troughcolor=BORDER,
    activebackground=ROSE,
    highlightthickness=0,
    bd=0,
    font=("Segoe UI", 10)
).pack()

slider_labels = tk.Frame(root, bg=BG, width=460)
slider_labels.pack()

tk.Label(
    slider_labels,
    text="Distance priority",
    fg=MUTED,
    bg=BG
).pack(side="left", padx=65)

tk.Label(
    slider_labels,
    text="Safety priority",
    fg=MUTED,
    bg=BG
).pack(side="right", padx=65)


# Convert map coordinates to screen coordinates
def screen_position(location):

    x, y = locations[location]

    return 125 + x * 1000, 265 - y * 550


# Draw highlighted routes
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
            dash=dash,
            capstyle="round"
        )


# Draw the campus map
def draw_map(shortest=None, recommended=None):

    canvas.delete("all")

    # Draw available walking paths
    for start, end, distance, safety in paths:

        x1, y1 = screen_position(start)
        x2, y2 = screen_position(end)

        canvas.create_line(
            x1, y1, x2, y2,
            fill="#E9D7E0",
            width=3
        )

    # Draw recommended route in pink
    draw_route(recommended, ROSE, 8)

    # Draw shortest route in lavender
    draw_route(shortest, PURPLE, 4, (6, 5))

    # Draw campus locations
    for location in locations:

        x, y = screen_position(location)

        canvas.create_oval(
            x - 10, y - 10,
            x + 10, y + 10,
            fill=PINK,
            outline=ROSE,
            width=2
        )

        canvas.create_oval(
            x - 3, y - 3,
            x + 3, y + 3,
            fill=BERRY,
            outline=BERRY
        )

        canvas.create_text(
            x, y - 21,
            text=location,
            font=("Segoe UI", 10, "bold"),
            fill=BERRY
        )


# Find and compare routes
def find_routes():

    start = start_var.get()
    goal = goal_var.get()
    weight = safety_weight.get()

    if start == goal:

        message.config(
            text="Please select two different locations."
        )

        shortest_result.config(text="--")
        safety_result.config(text="--")

        draw_map()
        return

    shortest, shortest_cost = astar(start, goal, 0)

    recommended, recommended_cost = astar(
        start, goal, weight
    )

    if not shortest or not recommended:

        message.config(text="No available route.")
        shortest_result.config(text="--")
        safety_result.config(text="--")

        draw_map()
        return

    short_stats = route_stats(shortest, weight)
    safe_stats = route_stats(recommended, weight)

    draw_map(shortest, recommended)

    shortest_result.config(
        text=(
            f"{short_stats['distance']:.2f} miles\n\n"
            + " -> ".join(shortest)
            + f"\n\nSafety: {short_stats['safety']}/10"
            + f"\nCombined Cost: {short_stats['cost']}"
        )
    )

    safety_result.config(
        text=(
            f"{safe_stats['distance']:.2f} miles\n\n"
            + " -> ".join(recommended)
            + f"\n\nSafety: {safe_stats['safety']}/10"
            + f"\nCombined Cost: {safe_stats['cost']}"
        )
    )

    message.config(
        text=f"Routes calculated | Safety weight: {weight:.2f}"
    )


# Find Routes button
tk.Button(
    root,
    text="♡  Find Routes",
    command=find_routes,
    font=("Segoe UI", 13, "bold"),
    bg=ROSE,
    fg="white",
    activebackground=BERRY,
    activeforeground="white",
    cursor="hand2",
    relief="flat",
    width=35,
    pady=7
).pack(pady=12)


# Map canvas
canvas = tk.Canvas(
    root,
    width=650,
    height=295,
    bg=WHITE,
    highlightbackground=BORDER,
    highlightthickness=1
)

canvas.pack()


# Map legend
legend = tk.Frame(root, bg=BG)
legend.pack(pady=6)

tk.Label(
    legend,
    text="━ Safety-Prioritized Route",
    fg=ROSE,
    bg=BG,
    font=("Segoe UI", 10, "bold")
).pack(side="left", padx=15)

tk.Label(
    legend,
    text="┄ Shortest Route",
    fg=PURPLE,
    bg=BG,
    font=("Segoe UI", 10, "bold")
).pack(side="left", padx=15)


# Results section
results_frame = tk.Frame(root, bg=BG)
results_frame.pack(pady=5)


# Shortest route card
shortest_card = tk.Frame(
    results_frame,
    bg=LAVENDER,
    padx=15,
    pady=10
)

shortest_card.grid(
    row=0, column=0,
    padx=8,
    sticky="nsew"
)

tk.Label(
    shortest_card,
    text="Shortest Route",
    font=("Segoe UI", 13, "bold"),
    fg=PURPLE,
    bg=LAVENDER
).pack()

shortest_result = tk.Label(
    shortest_card,
    text="--",
    font=("Segoe UI", 10),
    fg="#76569C",
    bg=LAVENDER,
    width=37,
    wraplength=300,
    justify="center"
)

shortest_result.pack(pady=5)


# Safety-prioritized route card
safety_card = tk.Frame(
    results_frame,
    bg=PINK,
    padx=15,
    pady=10
)

safety_card.grid(
    row=0, column=1,
    padx=8,
    sticky="nsew"
)

tk.Label(
    safety_card,
    text="♡ Safety-Prioritized Route",
    font=("Segoe UI", 13, "bold"),
    fg=BERRY,
    bg=PINK
).pack()

safety_result = tk.Label(
    safety_card,
    text="--",
    font=("Segoe UI", 10),
    fg=BERRY,
    bg=PINK,
    width=37,
    wraplength=300,
    justify="center"
)

safety_result.pack(pady=5)


# Status message
message = tk.Label(
    root,
    text="Select locations and click Find Routes.",
    font=("Segoe UI", 10),
    fg=MUTED,
    bg=BG
)

message.pack(pady=5)


# Disclaimer
tk.Label(
    root,
    text="Simulated UMBC campus data | A* Search",
    font=("Segoe UI", 9),
    fg=MUTED,
    bg=BG
).pack()

tk.Label(
    root,
    text="Not intended for real-world navigation.",
    font=("Segoe UI", 9),
    fg=MUTED,
    bg=BG
).pack(pady=(0, 8))


# Display initial map
draw_map()

root.mainloop()
