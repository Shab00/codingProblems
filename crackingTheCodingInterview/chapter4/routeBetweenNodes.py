from collections import deque

def has_route(graph: dict, start, end) -> bool:
    visited = {start}
    q = deque([start])

    while q:
        cur = q.popleft()
        if cur == end:
            return True
        for neighbour in graph[cur]:
            if neighbour not in visited:
                visited.add(neighbour)
                q.append(neighbour)

    return False

GREEN, RED, RESET = "\033[92m", "\033[91m", "\033[0m"

line = {"A": ["B"], "B": ["C"], "C": ["D"], "D": [], "E": ["A"]}

cycle = {1: [2], 2: [3], 3: [1], 4: []}

self_loop = {"X": ["X"], "Y": []}

branching = {
    "S": ["A", "B"],
    "A": ["C"],
    "B": ["D"],
    "C": [],
    "D": ["T"],
    "T": [],
}

diamond_loop = {"A": ["B", "C"], "B": ["D"], "C": ["D"], "D": ["A"], "E": []}

chain = {i: [i + 1] for i in range(499)}
chain[499] = []

tests = [
    # (graph, start, end, expected)

    # 1. Straight line
    (line, "A", "D", True),

    # 2. Direction matters
    (line, "D", "A", False),

    # 3. Longer route
    (line, "E", "D", True),

    # 4. Nothing points back to E
    (line, "A", "E", False),

    # 5. Start and end are the same node
    (line, "A", "A", True),

    # 6. Route goes round a cycle
    (cycle, 1, 3, True),

    # 7. Need to go round the cycle the long way
    (cycle, 3, 2, True),

    # 8. Cycle, but the target can't be reached (don't loop forever)
    (cycle, 1, 4, False),

    # 9. Node with no outgoing edges
    (cycle, 4, 1, False),

    # 10. Node points to itself (don't loop forever)
    (self_loop, "X", "Y", False),

    # 11. Only one branch leads to the target
    (branching, "S", "T", True),

    # 12. Wrong branch
    (branching, "A", "T", False),

    # 13. Right branch
    (branching, "B", "T", True),

    # 14. Two paths meet and loop back, target unreachable
    (diamond_loop, "A", "E", False),

    # 15. Long chain, forwards
    (chain, 0, 499, True),

    # 16. Long chain, backwards
    (chain, 499, 0, False),
]

for i, (graph, start, end, expected) in enumerate(tests, 1):
    result = has_route(graph, start, end)
    if result == expected:
        print(f"Test {i}: {GREEN}PASS{RESET}")
    else:
        print(f"Test {i}: {RED}FAIL{RESET}  {start} → {end}: expected {expected}, got {result}")
