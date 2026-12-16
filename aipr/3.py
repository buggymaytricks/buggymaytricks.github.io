
def minimax(node, alpha, beta, maximizing):
    if isinstance(node, int):
        return node

    if maximizing:
        value = float('-inf')

        for child in node:
            value = max(value, minimax(child, alpha, beta, False))
            alpha = max(alpha, value)

            if alpha >= beta:
                break

        return value

    else:
        value = float('inf')

        for child in node:
            value = min(value, minimax(child, alpha, beta, True))
            beta = min(beta, value)

            if alpha >= beta:
                break

        return value

tree = [[3, 5], [2, 9]]

result = minimax(tree, float('-inf'), float('inf'), True)

print("Best value:", result)
