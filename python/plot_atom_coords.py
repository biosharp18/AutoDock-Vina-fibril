import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D

def read_atom_coords(filename):
    """
    Reads a file with format:
    atom1 atom2 x1 y1 z1 x2 y2 z2 radius
    """
    atom_positions = {}

    with open(filename, "r") as f:
        for i, line in enumerate(f): 
            if line.strip() == "":
                continue
            if i==0:
                continue # skip header line
            parts = line.split()

            # Parse
            a1 = int(parts[0])
            a2 = int(parts[1])
            x1, y1, z1 = map(float, parts[2:5])
            x2, y2, z2 = map(float, parts[5:8])
            radius = float(parts[8])

            # Store coords (avoid overwriting duplicates)
            if a1 not in atom_positions:
                atom_positions[a1] = (x1, y1, z1)
            if a2 not in atom_positions:
                atom_positions[a2] = (x2, y2, z2)

    return atom_positions


def plot_atoms(atom_positions):
    xs = []
    ys = []
    zs = []

    for atom_id, (x, y, z) in atom_positions.items():
        xs.append(x)
        ys.append(y)
        zs.append(z)

    fig = plt.figure(figsize=(8, 6))
    ax = fig.add_subplot(111, projection="3d")

    ax.scatter(xs, ys, zs, s=50)

    ax.set_xlabel("X")
    ax.set_ylabel("Y")
    ax.set_zlabel("Z")
    ax.set_title("3D Atom Positions")

    plt.tight_layout()
    plt.show()


if __name__ == "__main__":
    filename = "pairs_dump.txt"   # <-- change to your file name
    atom_positions = read_atom_coords(filename)
    plot_atoms(atom_positions)
