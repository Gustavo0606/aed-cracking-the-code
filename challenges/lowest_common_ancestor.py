from data_structures.node import Node


def lowest_common_ancestor(
    root: Node | None,
    value1: int,
    value2: int,
) -> int:
    if root is None:
        return None
    if root.get_value() > max(value1, value2):
        return lowest_common_ancestor(root.get_left_child(), value1, value2)
    elif root.get_value() < min(value1, value2):
        return lowest_common_ancestor(root.get_right_child(), value1, value2)
    return root.get_value()
