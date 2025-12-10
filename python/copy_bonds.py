def duplicate_bonds(input_file, output_file):
    rows = []

    # Read bonds
    with open(input_file, "r") as f:
        for line in f:
            if not line.strip() or line.startswith("#"):
                continue
            if line.startswith("atom1"):  # skip header
                continue
            parts = line.split()
            atom1 = int(parts[0])
            atom2 = int(parts[1])
            bond_type = parts[2]     # keep as string (0/1)
            rows.append((atom1, atom2, bond_type))

    # Compute atom offset
    max_atom_id = max(max(a1, a2) for a1, a2, _ in rows)
    offset = max_atom_id + 1

    # Duplicate with offset
    new_rows = []
    for a1, a2, bt in rows:
        new_rows.append((a1 + offset, a2 + offset, bt))

    # Write output (ONLY duplicated bonds)
    with open(output_file, "w") as f:
        f.write("atom1 atom2 bond_type\n")
        for a1, a2, bt in new_rows:
            f.write(f"{a1} {a2} {bt}\n")


# Example usage:
# duplicate_bonds("bonds.txt", "bonds_shifted.txt")
if __name__=="__main__":
    duplicate_bonds("bonds1.txt", "bonds2.txt")