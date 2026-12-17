from collections import deque

grid = [
    [0, 0, 0, 0, 0],
    [0, 1, 1, 1, 0],
    [0, 0, 0, 1, 0],
    [1, 1, 0, 0, 0],
    [0, 0, 0, 1, 0]
]

start = (0, 0)
goal = (3, 3)

visited = set()
# print(type(visited))

queue = deque()
queue.append(((0,0), [(0,0)]))
visited.add((0,0))


def validate(current):
    r, c = current
    if r<0 or r>4 or c<0 or c>4:
        return False
    elif grid[r][c] == 1:
        return False
    elif current in visited:
        return False
    else:
        return True

def generate(current):
    r,c = current
    expression = ((-1,0), (+1,0), (0,-1), (0,+1))
    neighbours = []
    for i in expression:
        nr, nc = i
        new_neighbour = (r+nr,c+nc)
        validated = validate(new_neighbour)
        if validated:
            neighbours.append(new_neighbour)
            visited.add(new_neighbour)

    return neighbours

while 1:
    if not queue:
        break

    current, path = queue.popleft()
    r, c = current

    if current == goal:
        print("Reached!")
        print("Shortest Path:", path)
        print("Path Length:", len(path) - 1)
        break

    else:
        neighbours = generate(current)
        for i in neighbours:
            new_path = path + [i]
            queue.append((i, new_path))
