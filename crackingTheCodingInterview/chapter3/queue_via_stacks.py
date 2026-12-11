"""
3.4 Queue via Stacks
====================

Implement a MyQueue class that works as a queue (first in, first out) but is
built using two stacks.

Reminder: a stack is last in, first out. A queue is first in, first out.

    add(1), add(2), add(3)
    remove() -> 1   (the oldest item comes out first)

Rules
-----
- Use two Python lists as your stacks, and only use stack operations on them:
  append(), pop() with no argument, [-1] to look at the top, and checking
  whether a list is empty.
  No pop(0), insert(), slicing, or any other indexing.
- remove() and peek() raise IndexError on an empty queue.
"""


class MyQueue:
    def __init__(self):
        self.stackOne = []
        self.stackTwo = []

    def add(self, value) -> None:
        self.stackOne.append(value)

    def remove(self):
        removed = None

        while self.stackOne:
            self.stackTwo.append(self.stackOne.pop())

        removed = self.stackTwo.pop()

        while self.stackTwo:
            self.stackOne.append(self.stackTwo.pop())

        return removed

    def peek(self):
        # return the oldest item without removing it
        peeked = None

        while self.stackOne:
            self.stackTwo.append(self.stackOne.pop())

        peeked = self.stackTwo[-1]

        while self.stackTwo:
            self.stackOne.append(self.stackTwo.pop())

        return peeked

    def is_empty(self) -> bool:
        return self.stackOne == []


# --------------------------------------------------------------------------
# Tests
# --------------------------------------------------------------------------

GREEN, RED, RESET = "\033[92m", "\033[91m", "\033[0m"


def run(ops):
    q = MyQueue()
    out = []
    for op, *args in ops:
        try:
            result = getattr(q, op)(*args)
        except IndexError:
            result = "error"
        if op != "add":
            out.append(result)
    return out


def run_tests():
    tests = [
        # (operations, expected outputs)

        # 1. Basic first in, first out
        ([("add", 1), ("add", 2), ("add", 3),
          ("remove",), ("remove",), ("remove",)],
         [1, 2, 3]),

        # 2. Empty queue
        ([("remove",), ("peek",)],
         ["error", "error"]),

        # 3. Peek doesn't remove
        ([("add", 1), ("add", 2), ("peek",), ("remove",), ("peek",)],
         [1, 1, 2]),

        # 4. Add after a remove
        ([("add", 1), ("add", 2), ("remove",), ("add", 3),
          ("remove",), ("remove",)],
         [1, 2, 3]),

        # 5. Lots of mixing adds and removes
        ([("add", 1), ("remove",), ("add", 2), ("add", 3), ("remove",),
          ("add", 4), ("remove",), ("remove",)],
         [1, 2, 3, 4]),

        # 6. is_empty
        ([("is_empty",), ("add", 5), ("is_empty",), ("remove",), ("is_empty",)],
         [True, False, 5, True]),

        # 7. Strings
        ([("add", "a"), ("add", "b"), ("remove",)],
         ["a"]),

        # 8. Peek after adding more
        ([("add", 1), ("add", 2), ("remove",), ("add", 3), ("add", 4),
          ("peek",), ("remove",), ("remove",), ("remove",)],
         [1, 2, 2, 3, 4]),

        # 9. Empty again after use
        ([("add", 1), ("remove",), ("remove",)],
         [1, "error"]),

        # 10. Many items
        ([("add", i) for i in range(100)] + [("remove",)] * 100,
         list(range(100))),
    ]

    for i, (ops, expected) in enumerate(tests, 1):
        result = run(ops)
        if result == expected:
            print(f"Test {i}: {GREEN}PASS{RESET}")
        else:
            print(f"Test {i}: {RED}FAIL{RESET}  expected {expected}, got {result}")


if __name__ == "__main__":
    run_tests()
