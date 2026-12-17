
stack = [((0, 0), [(0, 0)])]
visited = set()

def get_possible_states(jug_a, jug_b):

    pour_a_to_b = min(jug_a, 3 - jug_b)
    pour_b_to_a = min(jug_b, 4 - jug_a)

    possible_states = [
        (4, jug_b),                                  # Fill A
        (jug_a, 3),                                  # Fill B
        (0, jug_b),                                  # Empty A
        (jug_a, 0),                                  # Empty B
        (jug_a - pour_a_to_b, jug_b + pour_a_to_b), # Pour A -> B
        (jug_a + pour_b_to_a, jug_b - pour_b_to_a)  # Pour B -> A
    ]

    return possible_states


while stack:

    current_state, path = stack.pop()

    if current_state in visited:
        continue

    visited.add(current_state)

    jug_a, jug_b = current_state

    if jug_a == 2:
        print("Solution:", path)
        break

    possible_states = get_possible_states(jug_a, jug_b)

    for next_state in possible_states:

        if next_state not in visited:
            stack.append((next_state, path + [next_state]))

else:
    print("No solution found")
