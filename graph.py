import random
from collections import defaultdict


def intersects(edge1, edge2):

    source1, target1 = edge1
    source2, target2 = edge2

    return (
        source1.col < source2.col
        and target1.col > target2.col
    ) or (
        source1.col > source2.col
        and target1.col < target2.col
    )


def generate_edges(grid):

    adjacency_list = defaultdict(list)

    existing_edges = []

    rows = len(grid)

    for row in range(rows - 1):

        current_nodes = [
            n for n in grid[row]
            if n is not None
        ]

        next_nodes = [
            n for n in grid[row + 1]
            if n is not None
        ]

        for node in current_nodes:

            valid_targets = []
            fallback_targets = []

            for target in next_nodes:

                if abs(
                    node.col - target.col
                ) <= 2:

                    fallback_targets.append(
                        target
                    )

                    crossing = False

                    new_edge = (
                        node,
                        target
                    )

                    for edge in existing_edges:

                        if intersects(
                            new_edge,
                            edge
                        ):
                            crossing = True
                            break

                    if not crossing:
                        valid_targets.append(
                            target
                        )

            # Use fallback targets if all
            # non-crossing targets were filtered

            if not valid_targets:
                valid_targets = fallback_targets

            if not valid_targets:
                continue

            edge_count = min(
                len(valid_targets),
                random.randint(1, 3)
            )

            selected = random.sample(
                valid_targets,
                edge_count
            )

            for target in selected:

                adjacency_list[
                    node.id
                ].append(
                    target.id
                )

                existing_edges.append(
                    (node, target)
                )

    return adjacency_list


def get_all_nodes(grid):

    nodes = []

    for row in grid:
        for node in row:
            if node:
                nodes.append(node)

    return nodes


def build_adjacency_matrix(
        nodes,
        adjacency_list):

    node_ids = [
        node.id
        for node in nodes
    ]

    index = {}

    for i, node_id in enumerate(node_ids):
        index[node_id] = i

    size = len(nodes)

    matrix = [
        [0] * size
        for _ in range(size)
    ]

    for source in adjacency_list:

        for destination in adjacency_list[source]:

            i = index[source]
            j = index[destination]

            matrix[i][j] = 1

    return matrix, node_ids