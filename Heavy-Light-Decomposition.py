class SegmentTree:
    def __init__(self, data):
        self.n = len(data)
        self.tree = [0] * (2 * self.n)
        for i in range(self.n):
            self.tree[self.n + i] = data[i]
        for i in range(self.n - 1, 0, -1):
            self.tree[i] = self.tree[2*i] + self.tree[2*i+1]

    def update(self, idx, value):
        idx += self.n
        self.tree[idx] = value
        while idx > 1:
            idx //= 2
            self.tree[idx] = self.tree[2*idx] + self.tree[2*idx+1]

    def query(self, l, r):
        res = 0
        l += self.n
        r += self.n
        while l <= r:
            if l % 2 == 1:
                res += self.tree[l]
                l += 1
            if r % 2 == 0:
                res += self.tree[r]
                r -= 1
            l //= 2
            r //= 2
        return res

class HLD:
    def __init__(self, n):
        self.n = n
        self.adj = [[] for _ in range(n)]
        self.size = [0]*n
        self.parent = [0]*n
        self.depth = [0]*n
        self.heavy = [-1]*n
        self.head = [0]*n
        self.pos = [0]*n
        self.curPos = 0
        self.values = [0]*n

    def add_edge(self, u, v):
        self.adj[u].append(v)
        self.adj[v].append(u)

    def dfs(self, v, p):
        self.size[v] = 1
        self.parent[v] = p
        max_size = 0
        for u in self.adj[v]:
            if u == p:
                continue
            self.depth[u] = self.depth[v]+1
            self.dfs(u, v)
            self.size[v] += self.size[u]
            if self.size[u] > max_size:
                max_size = self.size[u]
                self.heavy[v] = u

    def decompose(self, v, h):
        self.head[v] = h
        self.pos[v] = self.curPos
        self.curPos += 1
        if self.heavy[v] != -1:
            self.decompose(self.heavy[v], h)
        for u in self.adj[v]:
            if u != self.parent[v] and u != self.heavy[v]:
                self.decompose(u, u)

    def build(self, root=0):
        self.dfs(root, -1)
        self.decompose(root, root)
        arr = [0]*self.n
        for i in range(self.n):
            arr[self.pos[i]] = self.values[i]
        self.seg = SegmentTree(arr)

    def update(self, v, val):
        self.seg.update(self.pos[v], val)

    def query(self, u, v):
        res = 0
        while self.head[u] != self.head[v]:
            if self.depth[self.head[u]] < self.depth[self.head[v]]:
                u, v = v, u
            res += self.seg.query(self.pos[self.head[u]], self.pos[u])
            u = self.parent[self.head[u]]
        if self.depth[u] > self.depth[v]:
            u, v = v, u
        res += self.seg.query(self.pos[u], self.pos[v])
        return res

# ---------------- Example Usage ----------------
if __name__ == "__main__":
    n = 7
    hld = HLD(n)
    edges = [(0,1),(0,2),(1,3),(1,4),(2,5),(2,6)]
    for u,v in edges:
        hld.add_edge(u,v)

    hld.values = [1,2,3,4,5,6,7]  # node values
    hld.build(0)

    print("Query sum from node 3 to 6:", hld.query(3,6))  # sum along path
    hld.update(2, 10)  # update node 2 value
    print("After update, sum from 3 to 6:", hld.query(3,6))
