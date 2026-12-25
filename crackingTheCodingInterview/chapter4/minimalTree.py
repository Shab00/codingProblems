import math

class TreeNode:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None

def minimal_tree(arr: list) -> TreeNode:
    if arr == []:
        return None

    mid = (len(arr) - 1) // 2
    
    root = TreeNode(arr[mid])

    root.left = minimal_tree(arr[:mid])
    root.right = minimal_tree(arr[mid + 1:])

    return root

GREEN, RED, RESET = "\033[92m", "\033[91m", "\033[0m"

def in_order(node):
    if node is None:
        return []
    return in_order(node.left) + [node.value] + in_order(node.right)

def height(node):
    if node is None:
        return 0
    return 1 + max(height(node.left), height(node.right))

def min_height(n):
    return math.ceil(math.log2(n + 1)) if n > 0 else 0

tests = [
    # input list

    # 1. Empty list
    [],

    # 2. Single value
    [1],

    # 3. Two values
    [1, 2],

    # 4. Three values: perfect tree
    [1, 2, 3],

    # 5. Four values
    [1, 2, 3, 4],

    # 6. Seven values: perfect tree
    [1, 2, 3, 4, 5, 6, 7],

    # 7. Eight values: one more than perfect
    [1, 2, 3, 4, 5, 6, 7, 8],

    # 8. Negatives and gaps
    [-10, -3, 0, 5, 9],

    # 9. Fifteen values
    list(range(1, 16)),

    # 10. Large list
    list(range(1000)),
]

for i, arr in enumerate(tests, 1):
    root = minimal_tree(list(arr))
    got_order = in_order(root)
    got_height = height(root)
    want_height = min_height(len(arr))
    if got_order == arr and got_height == want_height:
        print(f"Test {i}: {GREEN}PASS{RESET}")
    else:
        print(f"Test {i}: {RED}FAIL{RESET}  n={len(arr)}: "
              f"in-order ok={got_order == arr}, height {got_height} (want {want_height})")
