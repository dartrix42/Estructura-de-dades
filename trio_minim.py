def minTrioDegree(n: int, edges: list[list[int]]) -> int:
    adj = [[False] * (n + 1) for _ in range(n + 1)]
    grau = [0] * (n + 1)
    for u, v in edges:
        adj[u][v] = True
        adj[v][u] = True
        grau[u] += 1
        grau[v] += 1

    millor = -1
    for i in range(1, n + 1):
        for j in range(i + 1, n + 1):
            if not adj[i][j]:
                continue
            for k in range(j + 1, n + 1):
                if adj[i][k] and adj[j][k]:
                    g = grau[i] + grau[j] + grau[k] - 6
                    if millor == -1 or g < millor:
                        millor = g
    return millor
if __name__ == "__main__":
    print(minTrioDegree(6, [[1, 2], [1, 3], [2, 3], [1, 4], [2, 5], [3, 6], [4, 5], [5, 6]]))  # 3
    print(minTrioDegree(7, [[1, 2], [2, 3], [3, 1], [3, 4], [4, 5], [5, 6], [6, 4], [6, 7]]))  # 1
