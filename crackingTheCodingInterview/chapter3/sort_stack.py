"""
3.5 Sort Stack
==============

Write a program that sorts a stack so that the SMALLEST items are on top.

You may use ONE additional temporary stack, but you may not copy the items into
any other data structure (such as an array). The stack only supports these
operations: push, pop, peek and is_empty.

How the stack works in Python
-----------------------------
- The stack is a list where the END is the top.
      [5, 1, 4]  means 4 is on top.
- "Smallest on top" means the list ends up in DESCENDING order:
      [5, 4, 1]  means 1 is on top.

Rules
-----
- Only use stack operations: append() to push, pop() with no argument,
  [-1] to peek, and checking whether a list is empty.
  No sort(), sorted(), min(), max(), other indexing, or slicing.
- You may create ONE extra list to use as your temporary stack.
- Return the sorted stack. It can be the original list or your temporary one.
"""


def sort_stack(stack: list) -> list:
    temp = []


    while stack:
        cur = stack.pop()
        while temp and temp[-1] < cur:
            stack.append(temp.pop())
        temp.append(cur)

    return temp


# --------------------------------------------------------------------------
# Tests
# --------------------------------------------------------------------------

GREEN, RED, RESET = "\033[92m", "\033[91m", "\033[0m"


def run_tests():
    tests = [
        # (stack bottom → top, expected bottom → top)

        # 1. Empty stack
        ([], []),

        # 2. Single item
        ([1], [1]),

        # 3. Largest on top: needs fully reversing
        ([1, 2, 3], [3, 2, 1]),

        # 4. Already sorted
        ([3, 2, 1], [3, 2, 1]),

        # 5. Small mix
        ([2, 3, 1], [3, 2, 1]),

        # 6. Bigger mix
        ([5, 1, 4, 2, 3], [5, 4, 3, 2, 1]),

        # 7. Duplicates
        ([2, 1, 2, 1], [2, 2, 1, 1]),

        # 8. Negatives and zero
        ([0, -3, 5, -1], [5, 0, -1, -3]),

        # 9. All the same
        ([4, 4, 4], [4, 4, 4]),

        # 10. Scrambled
        ([7, 3, 9, 1, 8, 2], [9, 8, 7, 3, 2, 1]),

        # 11. Long list, worst-case order
        (list(range(20)), list(range(19, -1, -1))),
    ]

    for i, (values, expected) in enumerate(tests, 1):
        result = sort_stack(list(values))
        if result == expected:
            print(f"Test {i}: {GREEN}PASS{RESET}")
        else:
            print(f"Test {i}: {RED}FAIL{RESET}  {values}: expected {expected}, got {result}")


if __name__ == "__main__":
    run_tests()
