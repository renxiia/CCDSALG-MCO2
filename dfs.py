
from graph import get_all_nodes, generate_edges
from map_generator import generate_map


class Graph:

    def __init__(self, map_layout, adjacency):

        self.best_route = None
        self.path_type = ""
        self.most_nodes = True

        self.map_layout = map_layout
        self.graph = adjacency

        self.node_list = {}

        map_nodes = get_all_nodes(self.map_layout)
        i = 0

        while i < len(map_nodes):
            map_node = map_nodes[i]
            self.node_list[map_node.id] = map_node
            i += 1

    def count_nodes(self, route):
        node_count = 0
        i = 0

        while i < len(route):
            node_pos = route[i]

            if self.node_list[node_pos].type == self.path_type:
                node_count += 1

            i += 1

        return node_count

    def compare_routes(self, current_route):
        if self.best_route == None:
            return True

        current_count = self.count_nodes(current_route)
        best_count = self.count_nodes(self.best_route)

        if self.most_nodes:
            return current_count > best_count
        else:
            return current_count < best_count

    def dfs_recursive(self, current_node, current_route):
        current_route = current_route + [current_node]
        node = self.node_list[current_node]

        if node.row == len(self.map_layout) - 1:
            if self.compare_routes(current_route):
                self.best_route = current_route

        else:
            neighbors = self.graph.get(current_node, [])
            i = 0

            while i < len(neighbors):
                neighbor = neighbors[i]
                self.dfs_recursive(neighbor, current_route)
                i += 1

    def dfs(self, path_type, most_nodes):
        self.path_type = path_type
        self.most_nodes = most_nodes
        self.best_route = None

        start_nodes = self.map_layout[0]
        i = 0

        while i < len(start_nodes):
            start_node = start_nodes[i]

            if start_node != None:
                self.dfs_recursive(start_node.id, [])

            i += 1

        return self.best_route

    def print_route(self, route_name, route, path_type):
        print("\nDFS:", route_name)

        if route == None:
            print("No route found.")

        else:
            node_count = 0
            i = 0

            while i < len(route):
                node_pos = route[i]
                node = self.node_list[node_pos]

                print(node_pos, ";", node.type)

                if node.type == path_type:
                    node_count += 1

                i += 1

            print("Total", path_type, "nodes:", node_count)

    def run(self):
        paths = [
            ("Most treasure nodes", "Treasure", True),
            ("Most mystery nodes", "Mystery", True),
            ("Safest route", "Enemy", False),
            ("Most dangerous route", "Enemy", True)
        ]

        i = 0

        while i < len(paths):
            route_name, path_type, most_nodes = paths[i]

            best_route = self.dfs(path_type, most_nodes)
            self.print_route(route_name, best_route, path_type)

            i += 1