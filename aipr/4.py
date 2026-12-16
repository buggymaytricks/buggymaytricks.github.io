
from collections import deque

n = 3
start = (0,)*n
goal = (2,)*n

queue = deque([(start, [])])
visited = {start}

while queue:
    state, path = queue.popleft()

    if state == goal:
        print("Moves:")
        for move in path:
            print(move)
        break

    for a in range(3):
        disks = [i for i in range(n) if state[i] == a]

        if not disks:
            continue

        disk = min(disks)

        for b in range(3):
            if a == b:
                continue

            dest = [i for i in range(n) if state[i] == b]

            if not dest or disk < min(dest):
                new = list(state)
                new[disk] = b
                new = tuple(new)

                if new not in visited:
                    visited.add(new)
                    move = f"Move disk {disk+1}: {a} to {b}"
                    queue.append((new, path + [move]))
