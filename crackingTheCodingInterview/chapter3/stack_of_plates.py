"""
3.3 Stack of Plates
===================

Picture a real stack of plates. If it gets too tall it could topple over, so in
real life you'd start a new stack once the current one reaches a certain height.

Implement a data structure, SetOfStacks, that works the same way. It's made up
of several smaller stacks, and it starts a new stack whenever the current one
is full (reaches `capacity`). From the outside, push() and pop() must behave
exactly like a single stack: pop() returns the same values it would if
everything were in one big stack.

Follow-up: implement pop_at(index), which pops the top plate from one specific
sub-stack.

Rules for these tests
---------------------
- Keep the sub-stacks in self.stacks, a list of lists.
  self.stacks[0] is the oldest sub-stack, and the END of each list is its top.
- When a sub-stack becomes empty, remove it from self.stacks.
- pop_at() does NOT move plates between stacks to fill the gap. A sub-stack can
  be left with fewer plates than capacity.
- A push always goes onto the LAST sub-stack (or a new one if that's full).
- Raise IndexError when popping or peeking an empty set, or when pop_at() is
  given an index that doesn't exist.
"""


class SetOfStacks:
    def __init__(self, capacity: int):
        self.capacity = capacity
        self.stacks = []

    def push(self, value) -> None:
        if self.stacks == [] or len(self.stacks[-1]) >= self.capacity:
            self.stacks.append([])

        self.stacks[-1].append(value)

    def pop(self):

        num = self.stacks[-1].pop()

        if len(self.stacks[-1]) == 0:
            self.stacks.pop()

        return num

    def peek(self):

        return self.stacks[-1][-1]

    def is_empty(self) -> bool:
        return self.stacks == []

    def pop_at(self, index: int):
        num = self.stacks[index].pop()

        if len(self.stacks[index]) == 0:
            self.stacks.pop(index)

        return num


# --------------------------------------------------------------------------
# Tests
# --------------------------------------------------------------------------

GREEN, RED, RESET = "\033[92m", "\033[91m", "\033[0m"


def pushes(*values):
    return [("push", v) for v in values]


def run(capacity, ops):
    s = SetOfStacks(capacity)
    out = []
    for op, *args in ops:
        try:
            result = getattr(s, op)(*args)
        except IndexError:
            result = "error"
        if op != "push":
            out.append(result)
    return out, s.stacks


def run_tests():
    tests = [
        # (capacity, operations, expected outputs, expected self.stacks)

        # 1. Fills exactly one stack
        (3, pushes(1, 2, 3), [], [[1, 2, 3]]),

        # 2. One over capacity starts a new stack
        (3, pushes(1, 2, 3, 4), [], [[1, 2, 3], [4]]),

        # 3. Several stacks
        (3, pushes(1, 2, 3, 4, 5, 6, 7), [], [[1, 2, 3], [4, 5, 6], [7]]),

        # 4. Popping the only plate in a stack removes that stack
        (3, pushes(1, 2, 3, 4) + [("pop",)], [4], [[1, 2, 3]]),

        # 5. Popping across stacks
        (3, pushes(1, 2, 3, 4, 5, 6) + [("pop",)] * 4, [6, 5, 4, 3], [[1, 2]]),

        # 6. Pop from empty
        (3, [("pop",)], ["error"], []),

        # 7. Peek
        (3, pushes(1, 2, 3, 4) + [("peek",)], [4], [[1, 2, 3], [4]]),

        # 8. Peek on empty
        (3, [("peek",)], ["error"], []),

        # 9. Capacity of 1
        (1, pushes(1, 2, 3) + [("pop",)], [3], [[1], [2]]),

        # 10. is_empty
        (2, [("is_empty",)] + pushes(1) + [("is_empty",), ("pop",), ("is_empty",)],
         [True, False, 1, True], []),

        # ---- Follow-up: pop_at ----

        # 11. pop_at on the first stack (no rollover)
        (3, pushes(1, 2, 3, 4, 5, 6) + [("pop_at", 0)], [3], [[1, 2], [4, 5, 6]]),

        # 12. pop_at empties a stack, so it's removed
        (3, pushes(1, 2, 3, 4) + [("pop_at", 1)], [4], [[1, 2, 3]]),

        # 13. pop_at with an index that doesn't exist
        (3, pushes(1, 2, 3) + [("pop_at", 5)], ["error"], [[1, 2, 3]]),

        # 14. A push after pop_at goes on the LAST stack
        (3, pushes(1, 2, 3, 4) + [("pop_at", 0), ("push", 5)], [3], [[1, 2], [4, 5]]),

        # 15. pop_at empties a middle stack
        (1, pushes(1, 2, 3) + [("pop_at", 1)], [2], [[1], [3]]),

        # 16. Normal pops still work after pop_at
        (3, pushes(1, 2, 3, 4, 5, 6) + [("pop_at", 0)] + [("pop",)] * 4,
         [3, 6, 5, 4, 2], [[1]]),
    ]

    for i, (capacity, ops, expected_out, expected_stacks) in enumerate(tests, 1):
        out, stacks = run(capacity, ops)
        if out == expected_out and stacks == expected_stacks:
            print(f"Test {i}: {GREEN}PASS{RESET}")
        else:
            print(f"Test {i}: {RED}FAIL{RESET}")
            print(f"    outputs: expected {expected_out}, got {out}")
            print(f"    stacks:  expected {expected_stacks}, got {stacks}")


if __name__ == "__main__":
    run_tests()
