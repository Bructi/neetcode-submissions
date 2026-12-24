# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Codec:
    
    # Encodes a tree to a single string.
    def serialize(self, root: Optional[TreeNode]) -> str:
        def helper(node):
            if not node:
                return "None,"
            return str(node.val) + "," + helper(node.left) + helper(node.right)

        return helper(root)
        

        
    # Decodes your encoded data to tree.
    def deserialize(self, data: str) -> Optional[TreeNode]:
        def helper(values):
            value = next(values)
            if value == "None":
                return None
            node = TreeNode(int(value))
            node.left = helper(values)
            node.right = helper(values)
            return node

        values = iter(data.split(","))
        return helper(values)
