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
        ax.text(x + 0.475, -y - 0.5, str(row["name"])[:2], fontsize=11,
                ha="center", va="center")
        ax.text(x + 0.475, -y - 0.85, str(row[sort_by])[:8], fontsize=6,
                ha="center", va="bottom")

    ax.set_xlim(-0.2, per_row + 0.2)
    ax.set_ylim(-rows - 0.2, 0.2)
    ax.set_aspect("equal")
    ax.axis("off")
    ax.set_title(title or f"Sorted by {sort_by}")

    plt.show()


if __name__ == "__main__":
    draw_sorted_grid("density_g_cm3", ascending=True, title="Sorted by density")
    draw_sorted_grid("atomic_mass", ascending=False, title="Heaviest first")
    draw_sorted_grid("name", title="Alphabetical")