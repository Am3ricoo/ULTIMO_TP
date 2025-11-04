from linkedBinaryTreeExtAbstract import LinkedBinaryTreeExtAbstract
from data_structures import LinkedBinaryTree
from data_structures import BinaryTreeNode

class LinkedBinaryTreeExt(LinkedBinaryTreeExtAbstract, LinkedBinaryTree):

    def hojas(self) -> list:
        hojas_list = []
        for node in self.preorder():
            if self.is_leaf(node):
                hojas_list.append(node.element)
        return hojas_list

    def nivel(self, nivel: int):
        if nivel < 0:
            return []
        current_level = 0
        level_nodes = []
        queue = [(self.root, 0)] if self.root else []
        while queue:
            node, node_level = queue.pop(0)
            if node_level == nivel:
                level_nodes.append(node)
            if node.left:
                queue.append((node.left, node_level + 1))
            if node.right:
                queue.append((node.right, node_level + 1))
        return level_nodes

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, LinkedBinaryTreeExt):
            return False
        
        def _are_equal(node1, node2):
            if node1 is None and node2 is None:
                return True
            if node1 is None or node2 is None:
                return False
            return (node1.element == node2.element and
                    _are_equal(node1.left, node2.left) and
                    _are_equal(node1.right, node2.right))
        
        return _are_equal(self.root, other.root)


