import math
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle

df = pd.read_csv("PeriodicTableCSV.csv")


def draw_sorted_grid(sort_by="number", ascending=True, per_row=10, title=None):

    data = df.sort_values(sort_by, ascending=ascending, na_position="last").reset_index(drop=True)
    rows = math.ceil(len(data) / per_row)

    fig, ax = plt.subplots(figsize=(per_row * 0.8, rows * 0.8))

    for i, row in data.iterrows():
        x = i % per_row
        y = i // per_row
        ax.add_patch(Rectangle((x, -y - 0.95), 0.95, 0.95,
                               fill=False, edgecolor="black"))
        ax.text(x + 0.05, -y - 0.05, str(row["number"]), fontsize=7, va="top")
        ax.text(x + 0.475, -y - 0.5, str(row["symbol"]), fontsize=11, ha="center", va="center")
        ax.text(x + 0.475, -y - 0.85, str(row[sort_by])[:8], fontsize=6, ha="center", va="bottom")

    ax.set_xlim(-0.2, per_row + 0.2)
    ax.set_ylim(-rows - 0.2, 0.2)
    ax.set_aspect("equal")
    ax.axis("off")
    ax.set_title(title or f"Sorted by {sort_by}")

    plt.show()

def get_left_step_coords(z):
    # Block column ranges: f (0-13), d (14-23), p (24-29), s (30-31)
    if z == 1:
        # Bifurcated H: spans p-block halogen col (29) and s-block alkali col (30)
        return 29, 0, 1.95
    if z == 2:
        # He placed above Be at top of s-block (col 31)
        return 31, 0, 0.95

    # Standard period rows (1-indexed -> shifted for top H/He row)
    if 3 <= z <= 4:
        return 30 + (z - 3), 1, 0.95
    if 5 <= z <= 10:
        return 24 + (z - 5), 2, 0.95
    if 11 <= z <= 12:
        return 30 + (z - 11), 2, 0.95
    if 13 <= z <= 18:
        return 24 + (z - 13), 3, 0.95
    if 19 <= z <= 20:
        return 30 + (z - 19), 3, 0.95
    if 21 <= z <= 30:
        return 14 + (z - 21), 4, 0.95
    if 31 <= z <= 36:
        return 24 + (z - 31), 4, 0.95
    if 37 <= z <= 38:
        return 30 + (z - 37), 4, 0.95
    if 39 <= z <= 48:
        return 14 + (z - 39), 5, 0.95
    if 49 <= z <= 54:
        return 24 + (z - 49), 5, 0.95
    if 55 <= z <= 56:
        return 30 + (z - 55), 5, 0.95
    if 57 <= z <= 70:
        return 0 + (z - 57), 6, 0.95
    if 71 <= z <= 80:
        return 14 + (z - 71), 6, 0.95
    if 81 <= z <= 86:
        return 24 + (z - 81), 6, 0.95
    if 87 <= z <= 88:
        return 30 + (z - 87), 6, 0.95
    if 89 <= z <= 102:
        return 0 + (z - 89), 7, 0.95
    if 103 <= z <= 112:
        return 14 + (z - 103), 7, 0.95
    if 113 <= z <= 118:
        return 24 + (z - 113), 7, 0.95
    if z == 119:
        return 30, 7, 0.95

    return 0, 7, 0.95


def draw_left_step_grid(subtitle_col="atomic_mass", title=None):
    # Modified version of Charles Janet's Left-Step Periodic Table which puts Helium above Beryllium
    # and bridges Hydrogen placement to link Hydrogen to alkali metals and halogens in order to
    # address Hydrogen's one valence electron and one electron short of a valence shell.
    # Also allows for the addition of new elements as they are discovered
    data = df.sort_values("number", ascending=True).reset_index(drop=True)
    cols = 32
    rows = 8

    fig, ax = plt.subplots(figsize=(cols * 0.55, rows * 0.85))

    for _, row in data.iterrows():
        z = int(row["number"])
        x, y, width = get_left_step_coords(z)
        center_x = x + (width / 2)

        ax.add_patch(Rectangle((x, -y - 0.95), width, 0.95,
                               fill=False, edgecolor="black"))
        ax.text(x + 0.05, -y - 0.05, str(z), fontsize=7, va="top")
        ax.text(center_x, -y - 0.5, str(row["symbol"]), fontsize=11, ha="center", va="center")
        ax.text(center_x, -y - 0.85, str(row[subtitle_col])[:8], fontsize=6, ha="center", va="bottom")

    ax.set_xlim(-0.2, cols + 0.2)
    ax.set_ylim(-rows - 0.2, 0.2)
    ax.set_aspect("equal")
    ax.axis("off")
    ax.set_title(title)

    plt.show()

if __name__ == "__main__":
    #draw_sorted_grid("density_g_cm3", ascending=True, title="Sorted by density")
    #draw_sorted_grid("atomic_mass", ascending=False, title="Heaviest first")
    #draw_sorted_grid("name", title="Alphabetical")
    draw_left_step_grid("atomic_mass", title="Modified Left-Step Periodic Table (Charles Janet + Eric Scerri)")
