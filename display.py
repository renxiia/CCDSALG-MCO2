from map_generator import generate_map

LABELS = {
    "Enemy": "ENE",
    "Mystery": "MYS",
    "Treasure": "TRE",
    "Rest": "RES",
    "Merchant": "MER",
}


def print_node_table(grid):
    rows = len(grid)
    cols = len(grid[0])

    header = "Row | " + " ".join(f"C{c:<2}" for c in range(cols))
    print("\nNODE TYPE TABLE\n")
    print(header)
    print("-" * len(header))

    # highest row first, like the game (start at the bottom)
    for r in range(rows - 1, -1, -1):
        cells = []
        for c in range(cols):
            node = grid[r][c]
            cells.append(LABELS[node.type] if node else "---")
        print(f"{r:>3} | " + " ".join(cells))

    print("\nENE=Enemy MYS=Mystery TRE=Treasure RES=Rest MER=Merchant")


def save_node_table_markdown(grid, filename="node_table.md"):
    # Writes the same table as markdown so it can be pasted into the report.
    rows = len(grid)
    cols = len(grid[0])

    lines = []
    lines.append("| Row | " + " | ".join(f"C{c}" for c in range(cols)) + " |")
    lines.append("|" + "---|" * (cols + 1))

    for r in range(rows - 1, -1, -1):
        cells = [
            LABELS[grid[r][c].type] if grid[r][c] else "-"
            for c in range(cols)
        ]
        lines.append(f"| {r} | " + " | ".join(cells) + " |")

    lines.append("")
    lines.append("ENE=Enemy, MYS=Mystery, TRE=Treasure, RES=Rest, MER=Merchant")

    with open(filename, "w") as f:
        f.write("\n".join(lines))


if __name__ == "__main__":
    grid = generate_map()
    print_node_table(grid)
    save_node_table_markdown(grid)