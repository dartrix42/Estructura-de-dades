class GrafHash:

    def __init__(self, ln=None, lv=None, lp=None):
        self._adj = {}
        self._m = 0

        if ln is not None:
            for x in ln:
                self.insert_vertex(x)

        if lv is not None:
            for i, (u, v) in enumerate(lv):
                p = 1 if lp is None else lp[i]
                self.insert_edge(u, v, p)

    def insert_vertex(self, x) -> None:
        if x not in self._adj:
            self._adj[x] = {}

    def insert_edge(self, n1, n2, p=1) -> None:
        if n2 not in self._adj[n1]:
            self._m += 1
        self._adj[n1][n2] = p
        self._adj[n2][n1] = p

    def remove_edge(self, n1, n2) -> None:
        if not self.has_edge(n1, n2):
            return
        del self._adj[n1][n2]
        del self._adj[n2][n1]
        self._m -= 1

    def remove_vertex(self, x) -> None:
        if x not in self._adj:
            return
        for y in self._adj[x]:
            del self._adj[y][x]
        self._m -= len(self._adj[x])
        del self._adj[x]

    def has_edge(self, n1, n2) -> bool:
        return n1 in self._adj and n2 in self._adj[n1]

    def weight(self, n1, n2):
        if not self.has_edge(n1, n2):
            return None
        return self._adj[n1][n2]

    def degree(self, x) -> int:
        return len(self._adj[x])

    def num_vertices(self) -> int:
        return len(self._adj)

    def num_edges(self) -> int:
        return self._m

    def vertices(self):
        return iter(self._adj)

    def edges(self, x):
        return iter(self._adj[x])


if __name__ == "__main__":
    g = GrafHash(["Sants Est.", "Pl. Sants", "Hostafr."],
                 [["Sants Est.", "Pl. Sants"], ["Pl. Sants", "Hostafr."]],
                 [1585, 511])
    print(g.has_edge("Pl. Sants", "Sants Est."))
    print(g.weight("Sants Est.", "Pl. Sants"))
    print(g.degree("Pl. Sants"))
