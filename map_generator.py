import random
from node import Node

ROWS = 8
COLS = 12


def random_node_type():
    r = random.randint(1, 100)

    if r <= 40:
        return "Enemy"
    elif r <= 65:
        return "Mystery"
    elif r <= 80:
        return "Treasure"
    elif r <= 95:
        return "Rest"
    else:
        return "Merchant"


def generate_map():

    grid = [[None for _ in range(COLS)]
            for _ in range(ROWS)]

    # first row
    first_count = random.randint(3, 5)

    cols = random.sample(
        range(COLS),
        first_count
    )

    for c in cols:
        grid[0][c] = Node(
            0,
            c,
            "Enemy"
        )

    # middle rows
    for r in range(1, ROWS - 1):

        count = random.randint(1, COLS)

        cols = random.sample(
            range(COLS),
            count
        )

        special_types = [
            "Treasure",
            "Rest",
            "Merchant"
        ]

        previous_type = None

        for c in sorted(cols):

            node_type = random_node_type()

            while (
                node_type == previous_type
                and node_type in special_types
            ):
                node_type = random_node_type()

            grid[r][c] = Node(
                r,
                c,
                node_type
            )

            previous_type = node_type

    # last row
    last_count = random.randint(3, 5)

    cols = random.sample(
        range(COLS),
        last_count
    )

    for c in cols:
        grid[ROWS - 1][c] = Node(
            ROWS - 1,
            c,
            "Rest"
        )

    return grid