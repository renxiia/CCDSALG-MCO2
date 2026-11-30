import time

from map_generator import (
    generate_map
)

from graph import (
    generate_edges,
    get_all_nodes,
    build_adjacency_matrix
)

from dfs import Graph as DFSGraph
from bfs import Graph as BFSGraph

from display import print_node_table

def print_map(grid):

    labels = {
        "Enemy": "ENE",
        "Mystery": "MYS",
        "Treasure": "TRE",
        "Rest": "RES",
        "Merchant": "MER"
    }

    print("\nMAP\n")

    for row in grid:

        for node in row:

            if node:

                print(
                    labels[node.type],
                    end=" "
                )

            else:

                print(
                    "---",
                    end=" "
                )

        print()


def main():

    grid = generate_map()

    adjacency_list = generate_edges(
        grid
    )

    nodes = get_all_nodes(
        grid
    )

    matrix, _ = (
        build_adjacency_matrix(
            nodes,
            adjacency_list
        )
    )

    print_node_table(grid)

    print("\nADJACENCY LIST\n")

    for key in adjacency_list:
        print(
            key,
            "->",
            adjacency_list[key]
        )

    print("\nADJACENCY MATRIX\n")

    for row in matrix:
        print(row)

    dfs_graph = DFSGraph(
        grid,
        adjacency_list
    )
    
    start_time = time.time()

    dfs_graph.run()

    print("DFS runtime: %s seconds" % (time.time() - start_time))

    bfs_graph = BFSGraph(
        grid,
        adjacency_list
    )

    start_time = time.time()
    
    bfs_graph.run()
    
    print("BFS runtime: %s seconds" % (time.time() - start_time))


if __name__ == "__main__":
    main()
