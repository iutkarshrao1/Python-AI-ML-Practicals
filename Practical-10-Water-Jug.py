
from collections import deque

def water_jug():
    capacity_a = 4
    capacity_b = 3

    start = (0, 0)
    target = 2

    queue = deque([(start, [])])
    visited = set()

    while queue:
        (a, b), path = queue.popleft()

        if (a, b) in visited:
            continue

        visited.add((a, b))

        current_path = path + [(a, b)]

        if a == target or b == target:
            print("Solution Found:")
            for state in current_path:
                print(state)
            return

        states = [
            (capacity_a, b),          # Fill A
            (a, capacity_b),          # Fill B
            (0, b),                   # Empty A
            (a, 0),                   # Empty B
            (a - min(a, capacity_b-b),
             b + min(a, capacity_b-b)),  # A to B
            (a + min(b, capacity_a-a),
             b - min(b, capacity_a-a))   # B to A
        ]

        for state in states:
            if state not in visited:
                queue.append((state, current_path))

    print("No Solution Found")

water_jug()
