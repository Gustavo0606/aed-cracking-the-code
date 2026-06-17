from data_structures.node import Node


def tree_height(root: Node | None) -> int:

    if root is None:
        return -1
    esquerda = tree_height(root.get_left_child())
    direita = tree_height(root.get_right_child())
    return 1 + max(esquerda, direita)
