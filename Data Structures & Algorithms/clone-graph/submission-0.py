"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        val_to_node = {}

        def dfs(node):
            if not node:
                return node
            elif node.val in val_to_node:
                return val_to_node[node.val]
            
            val_to_node[node.val] = Node(node.val)

            for neighbor in node.neighbors:
                val_to_node[node.val].neighbors.append(dfs(neighbor))
            
            return val_to_node[node.val]
        
        return dfs(node)
