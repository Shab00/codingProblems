from collections import deque


class TreeNode:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None


class Node:
    """Linked list node, same as Chapter 2."""
    def __init__(self, data):
        self.data = data
        self.next = None


def build_tree(values):
    """
    Build a tree from a level-order list, where None means 'no node here'.
    [4, 2, 6, 1, 3, 5, 7] builds the tree in the diagram above.
    """
    if not values or values[0] is None:
        return None
    root = TreeNode(values[0])
    q = deque([root])
    i = 1
    while q and i < len(values):
        node = q.popleft()
        if i < len(values) and values[i] is not None:
            node.left = TreeNode(values[i])
            q.append(node.left)
        i += 1
        if i < len(values) and values[i] is not None:
            node.right = TreeNode(values[i])
            q.append(node.right)
        i += 1
    return root


def to_list(head):
    out = []
    while head is not None:
        out.append(head.data)
        head = head.next
    return out

def list_of_depths(root: TreeNode) -> list:
    if root == None:
        return []

    q = deque([root])
    result = []

    while q:

        dummy = Node(None)
        tail = dummy

        for _ in range(len(q)):
            cur = q.popleft()
            tail.next = Node(cur.value)
            tail = tail.next

            if cur.left is not None:
                q.append(cur.left)
            if cur.right is not None:
                q.append(cur.right)

        result.append(dummy.next)
    return result

GREEN, RED, RESET = "\033[92m", "\033[91m", "\033[0m"

tests = [
    # (tree in level order, expected values at each depth)

    # 1. Empty tree
    ([], []),

    # 2. Just the root
    ([1], [[1]]),

    # 3. Root with two children
    ([1, 2, 3], [[1], [2, 3]]),

    # 4. Perfect tree from the diagram
    ([4, 2, 6, 1, 3, 5, 7], [[4], [2, 6], [1, 3, 5, 7]]),

    # 5. Only left children (a stick)
    ([1, 2, None, 3], [[1], [2], [3]]),

    # 6. Only right children
    ([1, None, 2, None, 3], [[1], [2], [3]]),

    # 7. Gaps in the tree
    ([1, 2, 3, None, 4, 5], [[1], [2, 3], [4, 5]]),

    # 8. One level made of nodes from different parents
    ([1, 2, 3, 4, None, None, 5], [[1], [2, 3], [4, 5]]),

    # 9. Uneven: one deep branch
    ([1, 2, 3, 4, None, None, None, 8], [[1], [2, 3], [4], [8]]),

    # 10. Bigger perfect tree (15 nodes, 4 depths)
    (list(range(1, 16)), [[1], [2, 3], [4, 5, 6, 7], list(range(8, 16))]),
]

for i, (values, expected) in enumerate(tests, 1):
    heads = list_of_depths(build_tree(values))
    result = [to_list(h) for h in heads]
    if result == expected:
        print(f"Test {i}: {GREEN}PASS{RESET}")
    else:
        print(f"Test {i}: {RED}FAIL{RESET}  expected {expected}, got {result}")
