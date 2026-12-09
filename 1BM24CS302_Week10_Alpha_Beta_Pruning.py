def alpha_beta(node, alpha, beta, maximizing, path="Root"):

    if isinstance(node, int):
        return node, path

    if maximizing:
        value = float('-inf')
        best_path = None

        for i, child in enumerate(node):
            child_value, child_path = alpha_beta(
                child, alpha, beta, False,
                path + " -> " + str(i + 1)
            )

            if child_value > value:
                value = child_value
                best_path = child_path

            alpha = max(alpha, value)

            if alpha >= beta:
                for j in range(i + 1, len(node)):
                    print("Pruned branch:",
                          path + " -> " + str(j + 1))
                break

        return value, best_path

    else:
        value = float('inf')
        best_path = None

        for i, child in enumerate(node):
            child_value, child_path = alpha_beta(
                child, alpha, beta, True,
                path + " -> " + str(i + 1)
            )

            if child_value < value:
                value = child_value
                best_path = child_path

            beta = min(beta, value)

            if beta <= alpha:
                for j in range(i + 1, len(node)):
                    print("Pruned branch:",
                          path + " -> " + str(j + 1))
                break

        return value, best_path

tree = [
    [
        [10, 9],
        [14, 18]
    ],
    [
        [5, 4],
        [50, 3]
    ]
]

print("Alpha-Beta Pruning Started\n")

value, best_path = alpha_beta(
    tree,
    float('-inf'),
    float('inf'),
    True
)

print("\nOptimal Root Value:", value)
print("Optimal Path:", best_path)
