
from collections import deque

grid = [
    [0,0,0,0,0],
    [0,1,1,1,0],
    [0,0,0,1,0],
    [1,1,0,0,0],
    [0,0,0,1,0]
]

start = (0,0)
goal = (4,4)

queue = deque([(start, [start])])
visited = {start}

while queue:
    (r,c), path = queue.popleft()

    if (r,c) == goal:
        print("Shortest path:", path)
        break

    for dr,dc in [(-1,0),(1,0),(0,-1),(0,1)]:
        nr, nc = r+dr, c+dc
        pos = (nr,nc)

        if (0 <= nr < 5 and 0 <= nc < 5
            and grid[nr][nc] == 0 and pos not in visited):

            visited.add(pos)
            queue.append((pos, path + [pos]))

else:
    print("No path found")
