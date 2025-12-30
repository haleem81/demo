# Define the Node class
class Node:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None


# Define function to sum even nodes
def sum_even_nodes(root):
    if root is None:
        return 0

    current_value = root.value if root.value % 2 == 0 else 0
    return current_value + sum_even_nodes(root.left) + sum_even_nodes(root.right)


# ------------- TEST CODE BELOW ------------- #

# Create a sample binary tree:
#           10
#          /  \
#         7    4
#        / \    \
#       6   3    8

root = Node(10)
root.left = Node(7)
root.right = Node(4)
root.left.left = Node(6)
root.left.right = Node(3)
root.right.right = Node(8)

# Call the function and print result
result = sum_even_nodes(root)
print("Sum of even nodes:", result)
