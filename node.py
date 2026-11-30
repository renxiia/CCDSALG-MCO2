class Node:
    def __init__(self, row, col, node_type):
        self.row = row
        self.col = col
        self.type = node_type
        self.id = f"({row},{col})"

    def __str__(self):
        return f"{self.id}:{self.type}"