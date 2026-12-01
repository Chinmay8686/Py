#Question 4: Binary Search Tree - Examination Scores
#Insert 45, 78, 32, 89, 56, 92, 67, 34, 85, 73, 61, 98 and perform the required tasks.
#• Ascending order = inorder traversal (Left, Root, Right). 
# • Highest = rightmost node; lowest = leftmost node. 
# • Count above 50: if a node is ≤ 50, skip its left subtree entirely. 
# • Delete 67 (node with two children): replace with inorder successor 73, then delete 73 from the right subtree. 
# • Average = sum of all scores / number of scores.

class Node:
    def __init__(self,key):
        self.key = key
        self.left = None
        self.right = None

    def insert(root, key):
        if root is None:
            return Node(key)
        if key < root.key:
            root.left = insert(root.left, key)
        elif key > root.key :
            root.right = insert(root.right, key )
        return root

    def inorder(root, out):
        if root:
            inorder(root.left)
