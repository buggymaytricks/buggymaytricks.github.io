
stack = [((0,0), [(0,0)])]
visited = set()

while stack:
    (x,y), path = stack.pop()

    if (x,y) in visited:
        continue

    visited.add((x,y))

    if x == 2:
        print("Solution:", path)
        break

    states = [
        (4,y), (x,3), (0,y), (x,0),
        (x-min(x,3-y), y+min(x,3-y)),
        (x+min(y,4-x), y-min(y,4-x))
    ]

    for state in states:
        if state not in visited:
            stack.append((state, path + [state]))

else:
    print("No solution")
