def duplicate_molecule(input_file, output_file, z_shift=4.7):
    rows = []

    # Read input
    with open(input_file, "r") as f:
        for line in f:
            if not line.strip() or line.startswith("#"):
                continue
            if line.startswith("atom1"):  # skip header
                continue
            parts = line.split()
            atom1 = int(parts[0])
            atom2 = int(parts[1])
            floats = list(map(float, parts[2:]))
            rows.append((atom1, atom2, floats))

    # Determine offset
    max_atom_id = max(max(r[0], r[1]) for r in rows)
    offset = max_atom_id + 1

    # Create duplicated rows only
    new_rows = []
    for atom1, atom2, vals in rows:
        new_vals = vals.copy()
        new_vals[2] += z_shift  # shift z1
        new_vals[5] += z_shift  # shift z2
        new_rows.append((atom1 + offset, atom2 + offset, new_vals))

    # Write ONLY the duplicated molecule
    with open(output_file, "w") as f:
        f.write("atom1 atom2 x1 y1 z1 x2 y2 z2 radiusbonded\n")
        for (a1, a2, vals) in new_rows:
            f.write(f"{a1} {a2} " + " ".join(f"{v:.6f}" for v in vals) + "\n")


# Example usage:
# duplicate_molecule("molecule.txt", "molecule_shifted.txt")

# Example usage:
# duplicate_molecule("molecule.txt", "molecule_duplicated.txt")
if __name__=="__main__":
    duplicate_molecule("pairs_dump1.txt", "pairs_dump2.txt")