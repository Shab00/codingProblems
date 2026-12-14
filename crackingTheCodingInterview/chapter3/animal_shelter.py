"""
3.6 Animal Shelter
==================

An animal shelter takes in only dogs and cats, and runs strictly on a
first in, first out basis.

Someone adopting can either:
- take the OLDEST animal in the shelter, meaning the one that arrived first,
  whether it's a dog or a cat, or
- say whether they want a dog or a cat, and get the oldest animal of that type.

They can't pick a specific animal.

Create the data structures to run this system, and implement:
    enqueue(animal)
    dequeue_any()
    dequeue_dog()
    dequeue_cat()

You can use Python's built-in list or collections.deque.

Rules for these tests
---------------------
- The dequeue methods return the Animal object itself.
- If there's no suitable animal, return None.
"""
from collections import deque

class Animal:
    def __init__(self, name: str):
        self.name = name

class Dog(Animal):
    pass


class Cat(Animal):
    pass


class AnimalShelter:
    def __init__(self) -> None:
        self._dogs: deque[Dog] = deque()
        self._cats: deque[Cat] = deque()
        self._order: int = 0

    def enqueue(self, animal: Animal) -> None:
        animal.order = self._order
        self._order += 1

        if isinstance(animal, Dog):
            self._dogs.append(animal)
        elif isinstance(animal, Cat):
            self._cats.append(animal)
        else:
            return None

    def dequeue_dog(self) -> Dog:
        if not self._dogs:
            return None
        return self._dogs.popleft()

    def dequeue_cat(self) -> Cat:
        if not self._cats:
            return None
        return self._cats.popleft()

    def dequeue_any(self) -> Animal:
        if not self._dogs and not self._cats:
            return None
        if not self._dogs:
            return self.dequeue_cat()
        if not self._cats:
            return self.dequeue_dog()

        if self._dogs[0].order < self._cats[0].order:
            return self.dequeue_dog()
        return self.dequeue_cat()


# --------------------------------------------------------------------------
# Tests
# --------------------------------------------------------------------------

GREEN, RED, RESET = "\033[92m", "\033[91m", "\033[0m"


def run(ops):
    shelter = AnimalShelter()
    out = []
    for op, *args in ops:
        if op == "enqueue":
            shelter.enqueue(args[0])
        else:
            result = getattr(shelter, op)()
            out.append(result.name if result is not None else None)
    return out


def run_tests():
    alternating = []
    for i in range(5):
        alternating.append(("enqueue", Dog(f"D{i}")))
        alternating.append(("enqueue", Cat(f"C{i}")))

    tests = [
        # (operations, expected names returned by the dequeue calls)

        # 1. dequeue_any follows arrival order
        ([("enqueue", Dog("Rex")), ("enqueue", Cat("Tom")), ("enqueue", Dog("Fido")),
          ("dequeue_any",), ("dequeue_any",), ("dequeue_any",)],
         ["Rex", "Tom", "Fido"]),

        # 2. Ask for a cat first
        ([("enqueue", Dog("Rex")), ("enqueue", Cat("Tom")), ("enqueue", Dog("Fido")),
          ("dequeue_cat",), ("dequeue_any",), ("dequeue_any",)],
         ["Tom", "Rex", "Fido"]),

        # 3. Only dogs, until there are none left
        ([("enqueue", Dog("Rex")), ("enqueue", Cat("Tom")), ("enqueue", Dog("Fido")),
          ("dequeue_dog",), ("dequeue_dog",), ("dequeue_dog",)],
         ["Rex", "Fido", None]),

        # 4. Empty shelter
        ([("dequeue_any",), ("dequeue_dog",), ("dequeue_cat",)],
         [None, None, None]),

        # 5. Only cats in the shelter
        ([("enqueue", Cat("A")), ("enqueue", Cat("B")),
          ("dequeue_dog",), ("dequeue_any",), ("dequeue_cat",)],
         [None, "A", "B"]),

        # 6. Mixed requests
        ([("enqueue", Cat("Tom")), ("enqueue", Dog("Rex")),
          ("enqueue", Cat("Kit")), ("enqueue", Dog("Fido")),
          ("dequeue_dog",), ("dequeue_any",), ("dequeue_any",),
          ("dequeue_cat",), ("dequeue_any",)],
         ["Rex", "Tom", "Kit", None, "Fido"]),

        # 7. New arrivals after an adoption
        ([("enqueue", Dog("A")), ("dequeue_any",),
          ("enqueue", Cat("B")), ("enqueue", Dog("C")),
          ("dequeue_any",), ("dequeue_any",)],
         ["A", "B", "C"]),

        # 8. Taking a cat doesn't change the dogs' order
        ([("enqueue", Dog("D1")), ("enqueue", Dog("D2")), ("enqueue", Cat("C1")),
          ("dequeue_cat",), ("dequeue_any",), ("dequeue_any",)],
         ["C1", "D1", "D2"]),

        # 9. Longer mix
        (alternating + [("dequeue_cat",), ("dequeue_cat",),
                        ("dequeue_any",), ("dequeue_any",),
                        ("dequeue_any",), ("dequeue_any",)],
         ["C0", "C1", "D0", "D1", "D2", "C2"]),

        # 10. Dogs run out, dequeue_any carries on with cats
        ([("enqueue", Dog("A")), ("enqueue", Cat("B")), ("enqueue", Cat("C")),
          ("dequeue_dog",), ("dequeue_any",), ("dequeue_any",), ("dequeue_any",)],
         ["A", "B", "C", None]),
    ]

    for i, (ops, expected) in enumerate(tests, 1):
        result = run(ops)
        if result == expected:
            print(f"Test {i}: {GREEN}PASS{RESET}")
        else:
            print(f"Test {i}: {RED}FAIL{RESET}  expected {expected}, got {result}")


if __name__ == "__main__":
    run_tests()
