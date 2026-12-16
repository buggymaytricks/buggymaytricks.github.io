
import heapq

start = (1, 2, 3, 4, 0, 6, 7, 5, 8)
goal  = (1, 2, 3, 4, 5, 6, 7, 8, 0)

def heuristic(state):
    h = 0
    for i, tile in enumerate(state):
        if tile != 0:
            g = goal.index(tile)
            h += abs(i//3 - g//3) + abs(i%3 - g%3)
    return h

def astar():
    pq = [(heuristic(start), 0, start, [start])]
    visited = set()

    while pq:
        f, cost, state, path = heapq.heappop(pq)

        if state == goal:
            return path

        if state in visited:
            continue
        visited.add(state)

        z = state.index(0)
        r, c = z//3, z%3

        for dr, dc in [(-1,0), (1,0), (0,-1), (0,1)]:
            nr, nc = r+dr, c+dc

            if 0 <= nr < 3 and 0 <= nc < 3:
                nz = nr*3 + nc
                new = list(state)
                new[z], new[nz] = new[nz], new[z]
                new = tuple(new)

                if new not in visited:
                    g = cost + 1
                    heapq.heappush(
                        pq, (g + heuristic(new), g, new, path + [new])
                    )

    return None

path = astar()

if path:
    for state in path:
        print(state[:3])
        print(state[3:6])
        print(state[6:])
        print()
    print("Moves:", len(path)-1)
else:
    print("No solution")
